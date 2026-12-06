"""Proteção local dos LogRecords emitidos pelos processos Telegram do OLV."""

import logging
import re


TOKEN = re.compile(
    r"(?<![0-9])[0-9]{6,15}(?::|%3a)[A-Za-z0-9_-]{25,}",
    re.IGNORECASE,
)
REDACTED = "[TOKEN TELEGRAM REDIGIDO]"


def redact(text):
    return TOKEN.sub(REDACTED, text)


def install():
    """Instala cedo no bootstrap, inclusive para handlers criados depois."""
    current = logging.getLogRecordFactory()
    if getattr(current, "_olv_telegram_redaction", False):
        return

    def protected_factory(*args, **kwargs):
        record = current(*args, **kwargs)
        try:
            message = record.getMessage()
        except Exception:
            record.msg = "Mensagem de log inválida [argumentos omitidos]"
            record.args = ()
        else:
            safe_message = redact(message)
            if safe_message != message:
                record.msg = safe_message
                record.args = ()
        if record.exc_info:
            # Materializa o traceback antes dos handlers para retirar também
            # credenciais guardadas no objeto de exceção.
            try:
                record.exc_text = redact(logging.Formatter().formatException(record.exc_info))
            except Exception:
                record.exc_text = "Falha ao formatar exceção [detalhes omitidos]"
            record.exc_info = None
        elif record.exc_text:
            record.exc_text = redact(record.exc_text)
        if record.stack_info:
            record.stack_info = redact(record.stack_info)
        return record

    protected_factory._olv_telegram_redaction = True
    logging.setLogRecordFactory(protected_factory)
    for name in ("httpx", "httpcore", "telegram.request"):
        logger = logging.getLogger(name)
        logger.setLevel(max(logger.level, logging.WARNING))
