"""Uma mensagem privada de usuário autorizado é a única entrada do bot."""
import re


def parse_allowlist(value: str) -> frozenset[int]:
    parts = [part.strip() for part in value.split(",")]
    if not all(re.fullmatch(r"[1-9][0-9]{0,18}", part) for part in parts):
        return frozenset()
    return frozenset(map(int, parts))


def allowed_update(update, allowed: frozenset[int]) -> bool:
    callback = getattr(update, "callback_query", None)
    message = getattr(callback if callback else update, "message", None)
    chat = getattr(message, "chat", None)
    user = getattr(callback if callback else message, "from_user", None)
    uid = getattr(user, "id", None)
    return (
        uid in allowed and not getattr(user, "is_bot", True)
        and getattr(chat, "type", None) == "private" and getattr(chat, "id", None) == uid
    )
