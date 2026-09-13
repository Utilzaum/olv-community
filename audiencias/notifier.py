"""Notificação console + Telegram (API pura via urllib).
Prioriza o Bot de Audiências (TELEGRAM_BOT_TOKEN_AUDIENCIA no .env)."""
import json
import urllib.request

from config.settings import settings


def _cfg():
    token = (
        settings.telegram_bot_token_audiencia
        or settings.telegram_bot_token_orquestrador
        or settings.telegram_bot_token_ia
        or settings.telegram_bot_token
        or ""
    ).strip()

    chat = (
        settings.telegram_chat_id
        or str(settings.telegram_admin_id or "")
    ).strip()

    return token, chat




def notificar(msg):
    print(msg, flush=True)
    token, chat = _cfg()

    if not token or not chat:
        return False

    try:
        req = urllib.request.Request(
            "https://api.telegram.org/bot" + token + "/sendMessage",
            data=json.dumps({"chat_id": chat, "text": msg}).encode(),
            headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=10)
        return True
    except Exception as e:
        print("[notifier] falha Telegram:", e)
        return False
