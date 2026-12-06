#!/usr/bin/env python3
"""Regressão local de logs, sem transporte de rede."""
import io
import logging
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from infra import telegram_log_safety as safety


class Redaction(unittest.TestCase):
    def setUp(self):
        self.factory = logging.getLogRecordFactory()
        self.names = ("httpx", "httpcore", "telegram.request")
        self.levels = {name: logging.getLogger(name).level for name in self.names}
        self.root = logging.getLogger()
        self.level = self.root.level
        self.root.setLevel(logging.DEBUG)
        self.token = "123456789:" + "a_" * 18
        self.url = "https://api.telegram.org/bot" + self.token + "/getMe"
        self.stream = io.StringIO()
        self.stream_handler = logging.StreamHandler(self.stream)
        self.root.addHandler(self.stream_handler)
        self.directory = tempfile.TemporaryDirectory()
        self.file = Path(self.directory.name) / "journal.fixture"
        safety.install()
        self.file_handler = logging.FileHandler(self.file, encoding="utf-8")
        self.root.addHandler(self.file_handler)

    def tearDown(self):
        for handler in (self.stream_handler, self.file_handler):
            self.root.removeHandler(handler)
            handler.close()
        self.directory.cleanup()
        self.root.setLevel(self.level)
        logging.setLogRecordFactory(self.factory)
        for name, level in self.levels.items():
            logging.getLogger(name).setLevel(level)

    def every_sink(self, *expected):
        self.file_handler.flush()
        for output in (self.stream.getvalue(), self.file.read_text()):
            self.assertNotIn(self.token, output)
            self.assertNotIn(self.token.replace(":", "%3A"), output)
            for item in expected:
                self.assertIn(item, output)

    def test_canais_e_diagnosticos(self):
        logger = logging.getLogger("telegram.ext.test_fixture")
        logger.warning("GET %s status=%s", self.url, 401)
        logger.error("transporte codificado %s", self.url.replace(self.token, self.token.replace(":", "%3A")))
        logger.warning("simulação de erro de formato %d %d", self.token)
        self.every_sink("status=401", "/getMe", safety.REDACTED, "argumentos omitidos")

    def test_excecao_encadeada(self):
        logger = logging.getLogger("telegram.test_fixture")
        try:
            try:
                raise ValueError("resposta simulada " + self.url)
            except ValueError as exc:
                raise RuntimeError("operação simulada") from exc
        except RuntimeError:
            logger.exception("Falha de transporte", stack_info=True)
        self.every_sink("RuntimeError: operação simulada", "ValueError:", safety.REDACTED)

    def test_niveis_idempotencia_e_registro_normal(self):
        original = logging.getLogRecordFactory()
        safety.install()
        self.assertIs(logging.getLogRecordFactory(), original)
        for name in self.names:
            logger = logging.getLogger(name)
            logger.info("marcador informativo suprimido %s", self.url)
            logger.warning("falha de transporte %s status=503", self.url)
        logging.getLogger("olv.fixture").info("diagnóstico preservado")
        self.every_sink("status=503", "diagnóstico preservado")
        self.assertNotIn("marcador informativo suprimido", self.stream.getvalue())

    def test_httpx_com_transporte_em_memoria(self):
        try:
            import httpx
        except ImportError:
            self.skipTest("httpx ausente neste Python")
        handler = lambda request: httpx.Response(503)
        with httpx.Client(transport=httpx.MockTransport(handler), trust_env=False) as client:
            try:
                client.get(self.url).raise_for_status()
            except httpx.HTTPStatusError:
                logging.getLogger("olv.fixture").exception("requisição sintética")
        self.every_sink("503", "HTTPStatusError", safety.REDACTED)


if __name__ == "__main__":
    unittest.main(verbosity=2)
