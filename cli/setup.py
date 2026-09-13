#!/usr/bin/env python3
"""Assistente de configuração do Agente Jurídico OLV Community."""

from __future__ import annotations

import getpass
import os
import stat
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"


def load_env_file() -> dict[str, str]:
    """Lê um .env simples sem depender de python-dotenv."""
    values: dict[str, str] = {}

    if not ENV_FILE.exists():
        return values

    for raw_line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()

        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()

        if (
            len(value) >= 2
            and value[0] == value[-1]
            and value[0] in {"'", '"'}
        ):
            value = value[1:-1]

        values[key] = value

    return values


def ask(
    env: dict[str, str],
    key: str,
    label: str,
    default: str = "",
    secret: bool = False,
) -> None:
    """Solicita um valor preservando configuração existente."""
    current = env.get(key, "")

    if current:
        shown_default = "configurado"
        prompt = f"{label} [{shown_default}]: "
    elif default:
        prompt = f"{label} [{default}]: "
    else:
        prompt = f"{label}: "

    if secret:
        value = getpass.getpass(prompt)
    else:
        value = input(prompt).strip()

    if not value:
        value = current or default

    if value:
        env[key] = value
    elif key in env:
        del env[key]


def ask_optional(
    env: dict[str, str],
    key: str,
    label: str,
    default: str = "",
) -> None:
    """Solicita uma configuração opcional."""
    ask(env, key, label, default=default)


def ask_secret(
    env: dict[str, str],
    key: str,
    label: str,
) -> None:
    """Solicita credencial sem ecoar o conteúdo."""
    ask(env, key, label, secret=True)


def write_env(env: dict[str, str]) -> None:
    """Grava o .env preservando apenas configurações conhecidas."""
    lines = [
        "# Agente Jurídico OLV Community",
        "# Gerado/atualizado por: ./olv setup",
        "",
    ]

    sections = [
        (
            "DJEN",
            [
                "OAB_NUMERO",
                "OAB_UF",
            ],
        ),
        (
            "OLLAMA",
            [
                "OLLAMA_URL",
                "OLLAMA_MODEL",
                "OLLAMA_MODEL_EXECUTOR",
                "OLLAMA_MODEL_PREV",
            ],
        ),
        (
            "OCR",
            [
                "OCR_LANG",
                "TESSERACT_CMD",
                "GLM_OCR_MODEL",
                "GLM_OCR_TIMEOUT",
            ],
        ),
        (
            "RAG",
            [
                "EMBEDDING_MODEL",
                "MAX_DISTANCE_ARTIGOS",
                "MAX_DISTANCE_BLOCOS",
                "MAX_DISTANCE_DICIONARIO",
            ],
        ),
        (
            "IA EXTERNA",
            [
                "ALLOW_EXTERNAL_FALLBACK",
                "DEEPSEEK_API_KEY",
            ],
        ),
        (
            "TELEGRAM",
            [
                "TELEGRAM_BOT_TOKEN",
                "TELEGRAM_BOT_TOKEN_AUDIENCIA",
                "TELEGRAM_BOT_TOKEN_IA",
                "TELEGRAM_BOT_TOKEN_ORQUESTRADOR",
                "TELEGRAM_BOT_TOKEN_PETICOES",
                "TELEGRAM_BOT_TOKEN_PREVIDENCIARIO",
                "TELEGRAM_CHAT_ID",
                "TELEGRAM_ADMIN_ID",
                "TELEGRAM_USER_IDS",
                "ADMIN_NOME",
            ],
        ),
    ]

    used: set[str] = set()

    for title, keys in sections:
        present = [key for key in keys if key in env and env[key] != ""]
        if not present:
            continue

        lines.append(f"# {title}")
        for key in keys:
            if key in env and env[key] != "":
                lines.append(f"{key}={env[key]}")
                used.add(key)
        lines.append("")

    # Preserva variáveis existentes que ainda não façam parte
    # do assistente, evitando destruição acidental de configuração.
    remaining = [
        key for key in env
        if key not in used
        and env[key] != ""
    ]

    if remaining:
        lines.append("# OUTRAS CONFIGURACOES EXISTENTES")
        for key in sorted(remaining):
            lines.append(f"{key}={env[key]}")
        lines.append("")

    ENV_FILE.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    # Credenciais não devem ficar legíveis por outros usuários.
    ENV_FILE.chmod(stat.S_IRUSR | stat.S_IWUSR)


def setup() -> None:
    print()
    print("=" * 64)
    print(" AGENTE JURÍDICO OLV COMMUNITY — SETUP")
    print("=" * 64)
    print()
    print("O assistente configura o funcionamento do software.")
    print("A identidade documental permanece nos templates.")
    print("Pressione Enter para preservar o valor atual ou aceitar o padrão.")
    print()

    env = load_env_file()

    print("── DJEN ──────────────────────────────────────────────────────")
    # DJEN_API_URL é infraestrutura do Community.
    # O usuário configura apenas os dados da própria OAB.
    ask(env, "OAB_NUMERO", "Número da OAB")
    ask(env, "OAB_UF", "UF da OAB", "RJ")

    print()
    print("── OLLAMA ───────────────────────────────────────────────────")
    ask(
        env,
        "OLLAMA_URL",
        "URL do Ollama",
        "http://localhost:11434",
    )
    ask(
        env,
        "OLLAMA_MODEL",
        "Modelo principal",
        "hf.co/unsloth/LFM2.5-1.2B-Instruct-GGUF:Q4_K_M",
    )
    ask(
        env,
        "OLLAMA_MODEL_EXECUTOR",
        "Modelo executor",
        "hf.co/unsloth/LFM2.5-1.2B-Instruct-GGUF:Q4_K_M",
    )
    ask(
        env,
        "OLLAMA_MODEL_PREV",
        "Modelo previdenciário",
        "hf.co/unsloth/LFM2.5-1.2B-Instruct-GGUF:Q4_K_M",
    )

    print()
    print("── OCR ──────────────────────────────────────────────────────")
    ask(
        env,
        "OCR_LANG",
        "Idiomas do Tesseract",
        "por+eng",
    )
    ask(
        env,
        "TESSERACT_CMD",
        "Executável do Tesseract",
        "/usr/bin/tesseract",
    )
    ask(
        env,
        "GLM_OCR_MODEL",
        "Modelo GLM-OCR",
        "glm-ocr",
    )
    ask(
        env,
        "GLM_OCR_TIMEOUT",
        "Timeout GLM-OCR (segundos)",
        "120",
    )

    print()
    print("── IA EXTERNA ───────────────────────────────────────────────")
    ask(
        env,
        "ALLOW_EXTERNAL_FALLBACK",
        "Permitir fallback de IA externa? (true/false)",
        "false",
    )

    if env.get("ALLOW_EXTERNAL_FALLBACK", "").lower() == "true":
        ask_secret(
            env,
            "DEEPSEEK_API_KEY",
            "Chave da API DeepSeek",
        )

    print()
    print("── TELEGRAM ─────────────────────────────────────────────────")
    
    telegram_token_keys = [
        "TELEGRAM_BOT_TOKEN",
        "TELEGRAM_BOT_TOKEN_AUDIENCIA",
        "TELEGRAM_BOT_TOKEN_IA",
        "TELEGRAM_BOT_TOKEN_ORQUESTRADOR",
        "TELEGRAM_BOT_TOKEN_PETICOES",
        "TELEGRAM_BOT_TOKEN_PREVIDENCIARIO",
    ]

    telegram_configured = any(
        env.get(key, "").strip()
        for key in telegram_token_keys
    )

    if env.get("TELEGRAM_CHAT_ID", "").strip():
        telegram_configured = True

    if env.get("TELEGRAM_USER_IDS", "").strip():
        telegram_configured = True

    admin_id = env.get("TELEGRAM_ADMIN_ID", "").strip()
    if admin_id and admin_id != "0":
        telegram_configured = True

    if telegram_configured:
        response = input(
            "Telegram já possui configuração. Deseja editar? [s/N]: "
        ).strip().lower()
        configure_telegram = response in {"s", "sim", "y", "yes"}
    else:
        response = input(
            "Deseja configurar Telegram? [s/N]: "
        ).strip().lower()
        configure_telegram = response in {"s", "sim", "y", "yes"}

    if configure_telegram:
        print()
        print("Configure apenas os bots que pretende utilizar.")
        print("Pressione Enter para preservar valores existentes.")
        print()

        ask_secret(
            env,
            "TELEGRAM_BOT_TOKEN",
            "Token do bot principal",
        )
        ask_secret(
            env,
            "TELEGRAM_BOT_TOKEN_AUDIENCIA",
            "Token do bot de audiências",
        )
        ask_secret(
            env,
            "TELEGRAM_BOT_TOKEN_IA",
            "Token do bot de IA",
        )
        ask_secret(
            env,
            "TELEGRAM_BOT_TOKEN_ORQUESTRADOR",
            "Token do bot orquestrador",
        )
        ask_secret(
            env,
            "TELEGRAM_BOT_TOKEN_PETICOES",
            "Token do bot de petições",
        )
        ask_secret(
            env,
            "TELEGRAM_BOT_TOKEN_PREVIDENCIARIO",
            "Token do bot previdenciário",
        )

        ask_optional(
            env,
            "TELEGRAM_CHAT_ID",
            "Chat ID",
        )
        ask_optional(
            env,
            "TELEGRAM_ADMIN_ID",
            "ID do administrador",
            "0",
        )
        ask_optional(
            env,
            "TELEGRAM_USER_IDS",
            "IDs dos usuários autorizados",
        )
        ask(
            env,
            "ADMIN_NOME",
            "Nome exibido do administrador",
            "Administrador",
        )
    else:
        print("Telegram não configurado nesta etapa.")

    print()
    print("── RAG ───────────────────────────────────────────────────────")
    print("Usando configuração interna padrão do Community.")
    print("Os parâmetros técnicos do RAG não precisam ser configurados.")
    print()

    write_env(env)

    print()
    print("=" * 64)
    print(" CONFIGURAÇÃO SALVA")
    print("=" * 64)
    print()
    print(f"Arquivo: {ENV_FILE}")
    print("Permissão: 600")
    print()
    print("Próximo passo recomendado:")
    print("  ./olv doctor")
    print()


def main() -> None:
    setup()


if __name__ == "__main__":
    main()
