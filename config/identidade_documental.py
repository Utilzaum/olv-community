from __future__ import annotations

import json
from pathlib import Path
from typing import Dict


BASE_DIR = Path(__file__).resolve().parent
IDENTIDADE_FILE = BASE_DIR / "identidade_documental.json"


CAMPOS_IDENTIDADE = (
    "advogado_nome",
    "advogado_oab",
    "advogado_uf",
    "advogado_endereco",
    "advogado_email",
    "advogado_telefone",
    "cidade_assinatura",
    "foro_eleicao",
)


def carregar_identidade_documental() -> Dict[str, str]:
    """
    Carrega a identidade documental configurada localmente.

    O arquivo identidade_documental.json é específico da instalação
    e não deve ser versionado no repositório público.
    """
    identidade = {campo: "" for campo in CAMPOS_IDENTIDADE}

    if not IDENTIDADE_FILE.exists():
        return identidade

    try:
        dados = json.loads(IDENTIDADE_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return identidade

    if not isinstance(dados, dict):
        return identidade

    for campo in CAMPOS_IDENTIDADE:
        valor = dados.get(campo, "")
        if valor is None:
            valor = ""
        identidade[campo] = str(valor).strip()

    return identidade


def identidade_documental_configurada() -> bool:
    """Retorna True quando existe ao menos um dado profissional configurado."""
    identidade = carregar_identidade_documental()
    return any(identidade.values())
