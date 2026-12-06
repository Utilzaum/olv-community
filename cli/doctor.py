#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
OLV Community — Doctor

Diagnóstico do ambiente de execução.

Princípio:
    o doctor diagnostica e orienta;
    não modifica configuração, banco ou ambiente.

Estados:
    OK    = funcional
    WARN  = opcional/não configurado
    ERROR = problema relevante
    INFO  = informação
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import sqlite3
import argparse
import stat
import subprocess
import sys
from pathlib import Path

import requests

from config.dashboard_auth import configured
from config.settings import settings


ROOT = Path(__file__).resolve().parent.parent


class Doctor:
    def __init__(self) -> None:
        self.errors = 0
        self.warnings = 0

    def ok(self, name: str, message: str) -> None:
        print(f"[OK]    {name:<24} {message}")

    def warn(self, name: str, message: str) -> None:
        self.warnings += 1
        print(f"[WARN]  {name:<24} {message}")

    def error(self, name: str, message: str) -> None:
        self.errors += 1
        print(f"[ERRO]  {name:<24} {message}")

    def info(self, name: str, message: str) -> None:
        print(f"[INFO]  {name:<24} {message}")

    # -----------------------------------------------------
    # Python
    # -----------------------------------------------------

    def check_python(self) -> None:
        version = sys.version_info

        if version >= (3, 10):
            self.ok(
                "Python",
                f"{version.major}.{version.minor}.{version.micro}",
            )
        else:
            self.error(
                "Python",
                f"{version.major}.{version.minor}.{version.micro} — Python 3.10+ recomendado",
            )

        self.info("Executável", sys.executable)

    # -----------------------------------------------------
    # Dependências
    # -----------------------------------------------------

    def check_dependencies(self) -> None:
        required = [
            "requests",
            "dotenv",
            "telebot",
            "docxtpl",
            "chromadb",
            "sentence_transformers",
            "bs4",
            "numpy",
            "cv2",
        ]

        missing = []

        for module in required:
            if importlib.util.find_spec(module) is None:
                missing.append(module)

        if not missing:
            self.ok("Dependências", "módulos principais disponíveis")
        else:
            self.error(
                "Dependências",
                "ausentes: " + ", ".join(missing),
            )

        # O dashboard é uma camada opcional do Community.
        dashboard_missing = []

        for module in ("streamlit", "pandas"):
            if importlib.util.find_spec(module) is None:
                dashboard_missing.append(module)

        if not dashboard_missing:
            self.ok(
                "Dashboard",
                "Streamlit e pandas disponíveis",
            )
        else:
            self.warn(
                "Dashboard",
                "dependências opcionais ausentes: "
                + ", ".join(dashboard_missing),
            )

    # -----------------------------------------------------
    # .env
    # -----------------------------------------------------

    def check_env(self) -> None:
        env = ROOT / ".env"

        if not env.exists():
            self.warn(".env", "opcional no modo local; use ./olv setup")
            return

        mode = stat.S_IMODE(env.stat().st_mode)

        if mode & (stat.S_IRWXG | stat.S_IRWXO):
            self.warn(
                ".env",
                f"permissão {oct(mode)} — recomendado 600",
            )
        else:
            self.ok(".env", f"presente, permissão {oct(mode)}")

    # -----------------------------------------------------
    # Configuração essencial
    # -----------------------------------------------------

    def check_configuration(self) -> None:
        if settings.oab_numero:
            self.ok("OAB", "número configurado")
        else:
            self.warn("OAB", "número da OAB não configurado")

        if settings.oab_uf:
            self.ok("UF da OAB", settings.oab_uf)
        else:
            self.error("UF da OAB", "não configurada")

        self.ok("DJEN", "endpoint configurado")
        if configured(settings.dashboard_password_hash):
            self.ok("Dashboard", "verificador configurado; acesso padrão local")
        else:
            self.warn("Dashboard", "desabilitado; configure em ./olv setup")

    # -----------------------------------------------------
    # Diretórios / arquivos
    # -----------------------------------------------------

    def check_structure(self) -> None:
        required_dirs = [
            "core",
            "infra",
            "orchestrator",
            "services",
            "schemas",
            "biblioteca_peticoes",
            "audiencias",
            "bots",
            "telegram_formatter",
        ]

        missing = [
            d for d in required_dirs
            if not (ROOT / d).is_dir()
        ]

        if missing:
            self.error(
                "Estrutura",
                "diretórios ausentes: " + ", ".join(missing),
            )
        else:
            self.ok("Estrutura", "diretórios principais presentes")

        required_files = [
            "infra/controladoria.db",
            "dicionario/dicionario_base.json",
            "leis_html/cc.html",
            "leis_html/cdc.html",
            "leis_html/clt.html",
            "leis_html/cpc.html",
            "services/templates/modelo_hipossuficiencia.docx",
            "services/templates/modelo_honorarios.docx",
            "services/templates/modelo_juntada.docx",
            "services/templates/modelo_peticao_geral.docx",
            "services/templates/modelo_procuracao.docx",
        ]

        missing = [
            f for f in required_files
            if not (ROOT / f).exists()
        ]

        if missing:
            self.warn(
                "Perfis opcionais",
                "ausentes: " + ", ".join(missing),
            )
        else:
            self.ok("Arquivos-base", "arquivos essenciais presentes")

    # -----------------------------------------------------
    # SQLite
    # -----------------------------------------------------

    def check_sqlite(self) -> None:
        db = ROOT / "infra/controladoria.db"

        if not db.exists():
            self.warn("SQLite", "controladoria.db não encontrado; perfil ainda não inicializado")
            return

        try:
            with sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True) as conn:
                conn.execute("PRAGMA integrity_check")
                result = conn.execute(
                    "PRAGMA integrity_check"
                ).fetchone()

            if result and result[0] == "ok":
                self.ok("SQLite", "controladoria.db íntegro")
            else:
                self.error(
                    "SQLite",
                    f"integrity_check: {result}",
                )

        except sqlite3.Error as exc:
            self.error("SQLite", str(exc))

    # -----------------------------------------------------
    # Tesseract
    # -----------------------------------------------------

    def check_tesseract(self) -> None:
        configured = settings.tesseract_cmd

        executable = configured or shutil.which("tesseract")

        if not executable:
            self.error("Tesseract", "executável não encontrado")
            return

        if not Path(executable).exists() and shutil.which(executable) is None:
            self.error("Tesseract", f"caminho inválido: {executable}")
            return

        try:
            result = subprocess.run(
                [executable, "--version"],
                capture_output=True,
                text=True,
                timeout=10,
            )

            first_line = result.stdout.splitlines()[0] if result.stdout else "versão não identificada"

            if result.returncode == 0:
                self.ok("Tesseract", first_line)
            else:
                self.error("Tesseract", "executável não respondeu corretamente")

        except Exception as exc:
            self.error("Tesseract", str(exc))

    # -----------------------------------------------------
    # Ollama
    # -----------------------------------------------------

    def check_ollama(self) -> None:
        if shutil.which("ollama"):
            self.ok("Ollama", "executável disponível")
        else:
            self.warn("Ollama", "executável opcional não encontrado")

    def check_ollama_server(self) -> None:
        url = settings.ollama_url.rstrip("/")

        try:
            response = requests.get(
                f"{url}/api/tags",
                timeout=5,
            )

            if response.status_code != 200:
                self.error(
                    "Ollama API",
                    f"HTTP {response.status_code}",
                )
                return

            data = response.json()
            models = data.get("models", [])

            self.ok(
                "Ollama API",
                f"servidor ativo — {len(models)} modelo(s)",
            )

            configured_models = {
                settings.ollama_model,
                settings.ollama_model_executor,
                settings.ollama_model_prev,
            }

            installed_names = {
                m.get("name")
                for m in models
                if m.get("name")
            }

            for model in sorted(configured_models):
                if not model:
                    continue

                if model in installed_names:
                    self.ok("Modelo Ollama", model)
                else:
                    self.warn(
                        "Modelo Ollama",
                        f"{model} não encontrado localmente",
                    )

        except requests.RequestException as exc:
            self.error(
                "Ollama API",
                f"servidor indisponível ({type(exc).__name__})",
            )
        except ValueError:
            self.error(
                "Ollama API",
                "resposta não é JSON válido",
            )

    # -----------------------------------------------------
    # RAG
    # -----------------------------------------------------

    def check_rag(self) -> None:
        db = ROOT / "db_vetorial"

        if not db.is_dir():
            self.error("RAG", "db_vetorial não encontrado")
            return

        if not any(db.iterdir()):
            self.error("RAG", "db_vetorial está vazio")
            return

        dictionary = ROOT / "dicionario/dicionario_base.json"

        if not dictionary.exists():
            self.error(
                "RAG",
                "dicionário jurídico não encontrado",
            )
            return

        try:
            import chromadb

            client = chromadb.PersistentClient(path=str(db))

            expected = [
                "legislacao_artigos",
                "legislacao_blocos",
                "dicionario_juridico",
            ]

            collections = {
                collection.name: collection
                for collection in client.list_collections()
            }

            missing = [
                name
                for name in expected
                if name not in collections
            ]

            if missing:
                self.error(
                    "RAG",
                    "collections ausentes: " + ", ".join(missing),
                )
                return

            for name in expected:
                collection = collections[name]
                count = collection.count()

                if count > 0:
                    self.ok(
                        "RAG",
                        f"{name} — {count} documento(s)",
                    )
                else:
                    self.error(
                        "RAG",
                        f"{name} — collection vazia",
                    )

        except Exception as exc:
            self.error(
                "RAG",
                f"falha ao abrir ChromaDB: {exc}",
            )
            return

        try:
            import json

            with dictionary.open(
                "r",
                encoding="utf-8",
            ) as fh:
                data = json.load(fh)

            if isinstance(data, dict):
                dictionary_count = len(data)
            elif isinstance(data, list):
                dictionary_count = len(data)
            else:
                dictionary_count = 0

            if dictionary_count > 0:
                self.ok(
                    "Dicionário",
                    f"{dictionary_count} entrada(s)",
                )
            else:
                self.error(
                    "Dicionário",
                    "arquivo válido, mas sem entradas",
                )

        except Exception as exc:
            self.error(
                "Dicionário",
                f"JSON inválido: {exc}",
            )

    # -----------------------------------------------------
    # DJEN
    # -----------------------------------------------------

    def check_djen(self) -> None:
        try:
            response = requests.get(
                settings.djen_api_url,
                headers={
                    "User-Agent": "Mozilla/5.0 (OLV-Community-Doctor)",
                    "Accept": "application/json",
                },
                timeout=10,
            )

            if response.status_code == 200:
                self.ok(
                    "DJEN API",
                    "endpoint respondeu HTTP 200",
                )
            else:
                self.warn(
                    "DJEN API",
                    f"endpoint respondeu HTTP {response.status_code}",
                )

        except requests.RequestException as exc:
            self.warn(
                "DJEN API",
                f"não foi possível testar ({type(exc).__name__})",
            )

    # -----------------------------------------------------
    # Telegram
    # -----------------------------------------------------

    def check_telegram(self) -> None:
        tokens = [
            settings.telegram_bot_token,
            settings.telegram_bot_token_audiencia,
            settings.telegram_bot_token_ia,
            settings.telegram_bot_token_orquestrador,
            settings.telegram_bot_token_peticoes,
            settings.telegram_bot_token_previdenciario,
        ]

        configured = sum(bool(token) for token in tokens)

        if configured == 0:
            self.warn(
                "Telegram",
                "não configurado — módulo opcional",
            )
        else:
            self.ok(
                "Telegram",
                f"{configured} bot(s) configurado(s)",
            )

    # -----------------------------------------------------
    # IA externa
    # -----------------------------------------------------

    def check_external_ai(self) -> None:
        if settings.allow_external_fallback:
            if settings.deepseek_api_key:
                self.ok(
                    "IA externa",
                    "fallback habilitado e chave configurada",
                )
            else:
                self.error(
                    "IA externa",
                    "fallback habilitado, mas chave ausente",
                )
        else:
            self.warn(
                "IA externa",
                "fallback externo desabilitado — normal",
            )

    # -----------------------------------------------------
    # Execução
    # -----------------------------------------------------

    def run(self, *, network: bool = False) -> int:
        print()
        print("OLV Community — Doctor")
        print("=" * 72)
        print()

        self.check_python()
        self.check_dependencies()
        self.check_env()
        self.check_configuration()
        self.check_structure()
        self.check_sqlite()
        self.check_tesseract()
        self.check_ollama()
        if network:
            self.check_ollama_server()
            self.check_djen()
        else:
            self.info("Rede", "sondas Ollama e DJEN omitidas; use --network para autorizar")
        if not (ROOT / "db_vetorial").is_dir():
            self.warn("RAG", "índice local não instalado")
        else:
            self.info("RAG", "diretório existente; índice não foi aberto")
        self.check_telegram()
        self.check_external_ai()

        print()
        print("=" * 72)
        print(
            f"Resultado: {self.errors} erro(s), "
            f"{self.warnings} aviso(s)."
        )

        if self.errors:
            print("Diagnóstico: ambiente requer correção.")
            return 1

        if self.warnings:
            print("Diagnóstico: ambiente funcional com avisos opcionais.")
            return 0

        print("Diagnóstico: ambiente saudável.")
        return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="olv doctor")
    parser.add_argument("--network", action="store_true", help="autoriza sondas de rede Ollama e DJEN")
    args = parser.parse_args(argv)
    return Doctor().run(network=args.network)


if __name__ == "__main__":
    raise SystemExit(main())
