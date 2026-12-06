import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from audiencias import cli, store
from audiencias.models import Audiencia
from audiencias.authorization import allowed_update, parse_allowlist
from cli import doctor, setup
from config.dashboard_auth import configured, create_verifier, session_marker, verify_password
from core.ocr.circuit_breaker import Circuito, estado_circuito
from core.ocr.config import Modo, RouterConfig, QuotaConfig

ROOT = Path(__file__).resolve().parents[1]
PASSWORD = "ensaio local fictício 42"


class CommunityC2(unittest.TestCase):
    def test_verifier_fail_closed_and_authentication(self):
        self.assertFalse(configured(""))
        self.assertFalse(verify_password(PASSWORD, "invalido"))
        a = create_verifier(PASSWORD)
        b = create_verifier(PASSWORD)
        self.assertTrue(configured(a))
        self.assertTrue(verify_password(PASSWORD, a))
        self.assertFalse(verify_password("errada de propósito", a))
        self.assertNotEqual(session_marker(a), session_marker(b))
        self.assertNotIn(PASSWORD, a)
        with self.assertRaises(ValueError):
            create_verifier(" " * 20)

    def test_setup_atomic_initial_and_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / ".env"
            env = {"EXISTENTE": "aspas ' e # e \\ e $nota"}
            with patch.object(setup, "ENV_FILE", path):
                with patch("builtins.input", return_value="c"), patch.object(setup, "ask_hidden", side_effect=[PASSWORD, PASSWORD]):
                    setup.configure_dashboard(env)
                setup.write_env(env)
                self.assertEqual(path.stat().st_mode & 0o777, 0o600)
                self.assertEqual(setup.load_env_file(), env)
                self.assertNotIn(PASSWORD, path.read_text())
                with patch("builtins.input", return_value="d"):
                    setup.configure_dashboard(env)
                setup.write_env(env)
                self.assertNotIn("OLV_DASHBOARD_PASSWORD_HASH", setup.load_env_file())
                with patch("builtins.input", return_value="c"), patch.object(setup, "ask_hidden", side_effect=[PASSWORD, "não coincide"]):
                    with self.assertRaises(ValueError):
                        setup.configure_dashboard(env)
            self.assertEqual(sorted(p.name for p in Path(d).iterdir()), [".env"])

    def test_dashboard_gate_before_repository_import(self):
        # Executa apenas o início real do painel com uma API Streamlit simulada.
        source = (ROOT / "dashboard.py").read_text().split("try:\n    from infra.repositorio", 1)[0]
        stop = type("Stop", (Exception,), {})
        rerun = type("Rerun", (Exception,), {})
        for verifier, typed, submitted, expected in (
            ("", "", False, stop),
            (create_verifier(PASSWORD), "senha errada sintética", True, stop),
            (create_verifier(PASSWORD), PASSWORD, True, rerun),
        ):
            fake = Mock()
            fake.session_state = {}
            fake.form.return_value = contextlib.nullcontext()
            fake.text_input.return_value = typed
            fake.form_submit_button.return_value = submitted
            fake.stop.side_effect = stop
            fake.rerun.side_effect = rerun
            with patch.dict("sys.modules", {"streamlit": fake, "pandas": Mock()}), patch(
                "config.settings.settings", SimpleNamespace(dashboard_password_hash=verifier)
            ), self.assertRaises(expected):
                exec(compile(source, "dashboard.py", "exec"), {})
            self.assertEqual("olv_dashboard_auth" in fake.session_state, expected is rerun)

    def test_doctor_default_network_gated(self):
        d = doctor.Doctor()
        with patch.object(d, "check_djen") as djen, patch.object(d, "check_ollama_server") as ollama, patch(
            "requests.get", side_effect=AssertionError("rede não permitida")
        ), contextlib.redirect_stdout(io.StringIO()):
            d.run()
            djen.assert_not_called()
            ollama.assert_not_called()
            d.run(network=True)
            djen.assert_called_once()
            ollama.assert_called_once()

    def test_doctor_sqlite_does_not_create_database(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(doctor, "ROOT", Path(directory)):
            d = doctor.Doctor()
            with contextlib.redirect_stdout(io.StringIO()):
                d.check_sqlite()
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_demo_without_writes_or_personal_data(self):
        self.assertIn("FICTÍCIA", cli.TEXTO_DEMO)
        self.assertIn("2099.0.00.0000", cli.TEXTO_DEMO)
        with patch("sys.argv", ["audiencias", "demo"]), patch.object(cli, "processar_texto") as call:
            cli.main()
            call.assert_called_once_with(cli.TEXTO_DEMO, origem="demo")

    def test_preview_and_telegram_allowlist(self):
        a = SimpleNamespace(status_revisao="pendente")
        with patch.object(cli.extractor, "extrair_audiencias", return_value=[a]), patch.object(
            cli, "resumo", return_value="Prévia sintética"
        ), patch.object(cli.store, "upsert_many", return_value=(1, 0)) as persist, contextlib.redirect_stdout(io.StringIO()):
            cli.processar_texto("simulação", "teste")
            persist.assert_not_called()
            cli.processar_texto("simulação", "teste", gravar_rascunhos=True)
            persist.assert_called_once_with([a])
        update = SimpleNamespace(message=SimpleNamespace(
            from_user=SimpleNamespace(id=42, is_bot=False),
            chat=SimpleNamespace(id=42, type="private"),
        ))
        self.assertTrue(allowed_update(update, parse_allowlist("42")))
        self.assertFalse(allowed_update(update, parse_allowlist("42, inválido")))
        update.message.chat.type = "group"
        self.assertFalse(allowed_update(update, parse_allowlist("42")))

    def test_changed_event_requires_review_again(self):
        a = Audiencia(processo="FICTICIO", inicio="2099-04-15T14:30", sala="sala A",
                      status_revisao="confirmada")
        anterior = dict(a.to_dict(), uid=a.uid)
        with patch.object(store, "_load", return_value=[anterior]), patch.object(store, "_save") as save:
            nova = Audiencia(processo=a.processo, inicio=a.inicio, sala="sala B")
            store.upsert_many([nova])
            self.assertEqual(save.call_args.args[0][0]["status_revisao"], "pendente")

    def test_ocr_stays_local_and_checks_quota(self):
        self.assertEqual(str(RouterConfig().modo), "LOCAL_ONLY")
        self.assertIs(RouterConfig().modo, Modo.LOCAL_ONLY)
        self.assertFalse(RouterConfig().google_enabled)
        with self.assertRaises(ValueError):
            QuotaConfig(internal_rpm=20)
        self.assertIs(estado_circuito({"suspenso": False, "ate": 10}, 11), Circuito.HALF_OPEN)

    def test_installer_check_is_local(self):
        result = subprocess.run(["bash", "install.sh", "--check"], cwd=ROOT,
                                capture_output=True, text=True, check=True, timeout=10)
        self.assertIn("sem criar ambiente ou acessar a rede", result.stdout)
        self.assertIn('address = "127.0.0.1"', (ROOT / ".streamlit/config.toml").read_text())


if __name__ == "__main__":
    unittest.main()
