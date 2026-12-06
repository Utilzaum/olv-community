from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


# ============================================================
# OLV COMMUNITY — CONFIGURAÇÃO CENTRAL
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env", interpolate=False)


def _env(name: str, default: str = "") -> str:
    return os.getenv(name, default).strip()


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)

    if value is None:
        return default

    return value.strip().lower() in {
        "1",
        "true",
        "yes",
        "sim",
        "on",
    }


def _env_int(name: str, default: int = 0) -> int:
    value = os.getenv(name)

    if value is None or not value.strip():
        return default

    try:
        return int(value.strip())
    except ValueError:
        return default


@dataclass(frozen=True)
class Settings:
    # --------------------------------------------------------
    # Projeto
    # --------------------------------------------------------

    base_dir: Path = BASE_DIR
    dashboard_password_hash: str = _env("OLV_DASHBOARD_PASSWORD_HASH")

    # --------------------------------------------------------
    # DJEN
    # --------------------------------------------------------

    djen_api_url: str = _env(
        "DJEN_API_URL",
        "https://comunicaapi.pje.jus.br/api/v1/comunicacao",
    )

    oab_numero: str = _env("OAB_NUMERO")
    oab_uf: str = _env("OAB_UF")

    # --------------------------------------------------------
    # Ollama
    # --------------------------------------------------------

    ollama_url: str = _env(
        "OLLAMA_URL",
        "http://localhost:11434",
    )

    ollama_model: str = _env(
        "OLLAMA_MODEL",
        "hf.co/unsloth/LFM2.5-1.2B-Instruct-GGUF:Q4_K_M",
    )

    ollama_model_executor: str = _env(
        "OLLAMA_MODEL_EXECUTOR",
        "hf.co/unsloth/LFM2.5-1.2B-Instruct-GGUF:Q4_K_M",
    )

    ollama_model_prev: str = _env(
        "OLLAMA_MODEL_PREV",
        "qwen2.5:3b-instruct-q4_K_M",
    )

    # --------------------------------------------------------
    # OCR com GLM-OCR
    # --------------------------------------------------------

    glm_ocr_model: str = _env(
        "GLM_OCR_MODEL",
        "glm-ocr",
    )

    glm_ocr_timeout: int = _env_int(
        "GLM_OCR_TIMEOUT",
        180,
    )

    # --------------------------------------------------------
    # IA externa
    # --------------------------------------------------------

    deepseek_api_key: str = _env("DEEPSEEK_API_KEY")

    allow_external_fallback: bool = _env_bool(
        "ALLOW_EXTERNAL_FALLBACK",
        False,
    )

    # --------------------------------------------------------
    # OCR
    # --------------------------------------------------------

    ocr_lang: str = _env(
        "OCR_LANG",
        "por+eng",
    )

    tesseract_cmd: str = _env("TESSERACT_CMD")

    # --------------------------------------------------------
    # RAG
    # --------------------------------------------------------

    embedding_model: str = _env(
        "EMBEDDING_MODEL",
        "paraphrase-multilingual-MiniLM-L12-v2",
    )

    max_distance_artigos: float = float(
        _env("MAX_DISTANCE_ARTIGOS", "0.55")
    )

    max_distance_blocos: float = float(
        _env("MAX_DISTANCE_BLOCOS", "0.60")
    )

    max_distance_dicionario: float = float(
        _env("MAX_DISTANCE_DICIONARIO", "0.50")
    )

    # --------------------------------------------------------
    # Calendário / iCalendar
    # --------------------------------------------------------
    #
    # Opcional. Quando preenchidos, estes dados serão usados
    # como ORGANIZER nos arquivos .ics gerados.
    #

    calendar_organizer_name: str = _env(
        "CALENDAR_ORGANIZER_NAME"
    )

    calendar_organizer_email: str = _env(
        "CALENDAR_ORGANIZER_EMAIL"
    )

    # --------------------------------------------------------
    # Telegram
    # --------------------------------------------------------

    telegram_bot_token: str = _env("TELEGRAM_BOT_TOKEN")

    telegram_bot_token_audiencia: str = _env(
        "TELEGRAM_BOT_TOKEN_AUDIENCIA"
    )

    telegram_bot_token_ia: str = _env(
        "TELEGRAM_BOT_TOKEN_IA"
    )

    telegram_bot_token_orquestrador: str = _env(
        "TELEGRAM_BOT_TOKEN_ORQUESTRADOR"
    )

    telegram_bot_token_peticoes: str = _env(
        "TELEGRAM_BOT_TOKEN_PETICOES"
    )

    telegram_bot_token_previdenciario: str = _env(
        "TELEGRAM_BOT_TOKEN_PREVIDENCIARIO"
    )

    telegram_chat_id: str = _env("TELEGRAM_CHAT_ID")

    telegram_admin_id: int = _env_int(
        "TELEGRAM_ADMIN_ID",
        0,
    )

    telegram_user_ids: str = _env("TELEGRAM_USER_IDS")

    admin_nome: str = _env("ADMIN_NOME", "Administrador")


settings = Settings()
