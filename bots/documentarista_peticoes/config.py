"""Configurações do Bot Documentarista de Petições."""
from pathlib import Path

from config.settings import settings

# Token do Telegram
TELEGRAM_BOT_TOKEN = settings.telegram_bot_token_peticoes

# Usuários autorizados (vazio = aberto a todos)
AUTHORIZED_USERS = [
    int(x) for x in settings.telegram_user_ids.split(",") if x.strip()
]

# Caminhos
BASE_DIR = Path(__file__).resolve().parent.parent.parent
BIBLIOTECA_DIR = BASE_DIR / "biblioteca_peticoes"
LOGS_DIR = BASE_DIR / "logs" / "bot_peticoes"
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Identificação
BOT_NAME = "Documentarista de Petições"
BOT_VERSION = "1.0.0"
