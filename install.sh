#!/usr/bin/env bash

set -Eeuo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${PROJECT_ROOT}/.venv"
PYTHON_BIN=""
MODE="${1:-}"
if [[ $# -gt 1 || ( -n "$MODE" && "$MODE" != "--check" ) ]]; then
    printf 'Uso: bash install.sh [--check]\n' >&2
    exit 2
fi

log() {
    printf '\n[OLV] %s\n' "$1"
}

ok() {
    printf '[OK] %s\n' "$1"
}

warn() {
    printf '[WARN] %s\n' "$1"
}

error() {
    printf '[ERRO] %s\n' "$1" >&2
}

fail() {
    error "$1"
    exit 1
}

trap 'error "Falha na linha ${LINENO}. Instalação interrompida."' ERR

cd "$PROJECT_ROOT"

log "Agente Jurídico OLV Community — instalação"

# ------------------------------------------------------------
# 1. Sistema operacional
# ------------------------------------------------------------

if [[ "$(uname -s)" != "Linux" ]]; then
    fail "Esta versão do instalador suporta oficialmente Linux."
fi

ok "Sistema operacional: Linux"

# ------------------------------------------------------------
# 2. Python
# ------------------------------------------------------------

if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="$(command -v python3)"
else
    fail "Python 3 não encontrado."
fi

PYTHON_VERSION="$("$PYTHON_BIN" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"

if ! "$PYTHON_BIN" -c '
import sys
if sys.version_info < (3, 10):
    raise SystemExit(1)
'; then
    fail "Python 3.10 ou superior é necessário. Encontrado: ${PYTHON_VERSION}"
fi

ok "Python ${PYTHON_VERSION}"

# ------------------------------------------------------------
# 3. Ferramentas básicas
# ------------------------------------------------------------

for command in curl git; do
    if command -v "$command" >/dev/null 2>&1; then
        ok "$command disponível"
    else
        fail "$command não encontrado."
    fi
done

# ------------------------------------------------------------
# 4. Arquivos essenciais do projeto
# ------------------------------------------------------------

[[ -f "${PROJECT_ROOT}/requirements.txt" ]] \
    || fail "requirements.txt não encontrado."

[[ -f "${PROJECT_ROOT}/olv" ]] \
    || fail "Launcher ./olv não encontrado."

[[ -d "${PROJECT_ROOT}/config" ]] \
    || fail "Diretório config/ não encontrado."

ok "Estrutura básica do projeto encontrada"
if [[ "$MODE" == "--check" ]]; then
    ok "Pré-verificação concluída sem criar ambiente ou acessar a rede"
    exit 0
fi

# ------------------------------------------------------------
# 5. Ambiente virtual
# ------------------------------------------------------------

if [[ -d "$VENV_DIR" ]]; then
    warn "Ambiente virtual já existe: ${VENV_DIR}"
else
    log "Criando ambiente virtual..."
    "$PYTHON_BIN" -m venv "$VENV_DIR"
    ok "Ambiente virtual criado"
fi

VENV_PYTHON="${VENV_DIR}/bin/python"
VENV_PIP="${VENV_DIR}/bin/pip"

[[ -x "$VENV_PYTHON" ]] \
    || fail "Python do ambiente virtual não encontrado."

[[ -x "$VENV_PIP" ]] \
    || fail "pip do ambiente virtual não encontrado."

# ------------------------------------------------------------
# 6. Atualização do pip
# ------------------------------------------------------------

log "Atualizando ferramentas de instalação..."

"$VENV_PYTHON" -m pip install --upgrade pip setuptools wheel

ok "pip/setuptools/wheel atualizados"

# ------------------------------------------------------------
# 7. PyTorch CPU
# ------------------------------------------------------------

log "Instalando PyTorch CPU..."

"$VENV_PIP" install \
    torch \
    --index-url https://download.pytorch.org/whl/cpu

ok "PyTorch CPU instalado"

# ------------------------------------------------------------
# 8. Dependências do projeto
# ------------------------------------------------------------

log "Instalando dependências do OLV Community..."

"$VENV_PIP" install -r "${PROJECT_ROOT}/requirements.txt"

ok "Dependências instaladas"

# ------------------------------------------------------------
# 9. Verificação do PyTorch
# ------------------------------------------------------------

log "Validando PyTorch..."

"$VENV_PYTHON" - <<'PY'
import torch

print(f"  Torch: {torch.__version__}")
print(f"  CUDA disponível: {torch.cuda.is_available()}")
print(f"  CUDA compilado: {torch.version.cuda}")

if torch.version.cuda is not None:
    raise SystemExit(
        "PyTorch CUDA detectado. "
        "O instalador Community deve utilizar a variante CPU."
    )

print("  PyTorch CPU: OK")
PY

ok "PyTorch validado em modo CPU"

# ------------------------------------------------------------
# 10. pip check
# ------------------------------------------------------------

log "Verificando dependências..."

"$VENV_PIP" check

ok "Dependências sem conflitos"

# ------------------------------------------------------------
# 11. Permissões
# ------------------------------------------------------------

chmod +x "${PROJECT_ROOT}/olv"

ok "Launcher ./olv executável"

if [[ -f "${PROJECT_ROOT}/install.sh" ]]; then
    chmod +x "${PROJECT_ROOT}/install.sh"
fi

# ------------------------------------------------------------
# 12. Diretórios de runtime
# ------------------------------------------------------------

mkdir -p \
    "${PROJECT_ROOT}/logs" \
    "${PROJECT_ROOT}/db_vetorial"

ok "Diretórios de runtime preparados"

# ------------------------------------------------------------
# 13. Doctor
# ------------------------------------------------------------

log "Executando diagnóstico pós-instalação..."

if "${PROJECT_ROOT}/olv" doctor; then
    echo
    ok "Instalação concluída e ambiente diagnosticado"
else
    echo
    warn "A instalação terminou, mas o olv doctor encontrou problemas."
    echo
    echo "Execute novamente:"
    echo "  ./olv doctor"
    echo
    exit 1
fi

# ------------------------------------------------------------
# 14. Próximos passos
# ------------------------------------------------------------

cat <<'INFO'

============================================================
Agente Jurídico OLV Community
Instalação concluída
============================================================

Próximos passos:

1. Configure o ambiente:
   ./olv setup

2. Execute novamente o diagnóstico:
   ./olv doctor

3. Ative o ambiente virtual, se necessário:
   source .venv/bin/activate

Observações:

- O RAG utiliza PyTorch em CPU por padrão.
- GPU NVIDIA não é requisito do Community.
- Telegram é opcional.
- A identidade documental deve ser configurada nos templates.
- O instalador não configura credenciais nem tokens.
============================================================

INFO
