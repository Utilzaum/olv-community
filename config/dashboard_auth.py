"""Verificador local do Dashboard, sem conta ou senha padrão."""

import hashlib
import hmac
import re
import secrets

ITERATIONS = 600_000
FORMAT = re.compile(r"pbkdf2_sha256\$600000\$([0-9a-f]{32})\$([0-9a-f]{64})")
MIN_PASSWORD = 12
MAX_PASSWORD_BYTES = 1024


def configured(verifier: str) -> bool:
    return FORMAT.fullmatch(verifier) is not None


def _password_bytes(password: str) -> bytes:
    return password.encode("utf-8")


def create_verifier(password: str) -> str:
    data = _password_bytes(password)
    if not MIN_PASSWORD <= len(password) or not data.strip() or len(data) > MAX_PASSWORD_BYTES:
        raise ValueError("Use no mínimo 12 caracteres e até 1024 bytes.")
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", data, salt, ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${digest.hex()}"


def verify_password(password: str, verifier: str) -> bool:
    match = FORMAT.fullmatch(verifier)
    if not match:
        return False
    data = _password_bytes(password)
    if not MIN_PASSWORD <= len(password) or not data.strip() or len(data) > MAX_PASSWORD_BYTES:
        return False
    salt, expected = (bytes.fromhex(value) for value in match.groups())
    actual = hashlib.pbkdf2_hmac("sha256", data, salt, ITERATIONS)
    return hmac.compare_digest(expected, actual)


def session_marker(verifier: str) -> str:
    return hashlib.sha256(verifier.encode("ascii")).hexdigest()
