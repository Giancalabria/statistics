#!/usr/bin/env bash
# Levanta la app solo con las calculadoras por tema, la guía resuelta y la teoría.
#   → http://localhost:8501 (otro puerto: PUERTO=8502 ./levantar3.sh)
#
#   ./levantar3.sh          (desde la carpeta del proyecto; o `bash levantar3.sh`)
#
# Anda en la Mac y en Windows con Git Bash. En la Mac, mientras corre no se suspende. Para cortar: Ctrl+C.

cd "$(dirname "$0")" || exit 1
export APP_MODO=calculadoras
export PUERTO="${PUERTO:-8501}"
exec bash levantar.sh --sin-ia --server.port "$PUERTO"
