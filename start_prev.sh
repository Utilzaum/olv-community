#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ -x .venv/bin/python ]]; then
    exec .venv/bin/python -m core.previdenciario.bot_prev "$@"
fi
printf '%s\n' 'Execute bash install.sh antes de iniciar o Documentarista Previdenciário.' >&2
exit 1
