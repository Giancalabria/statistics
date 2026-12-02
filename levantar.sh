#!/usr/bin/env bash
# Levanta todo para usar la app: la IA local (Ollama + qwen3:8b) si hace falta, y la app en el navegador.
#
#   ./levantar.sh            (desde la carpeta del proyecto; o `bash levantar.sh` / `zsh levantar.sh`)
#   ./levantar.sh --sin-ia   (solo la app, sin tocar Ollama)
#
# Anda en la Mac y en Windows con Git Bash. En la Mac, mientras corre no se suspende. Para cortar: Ctrl+C.

cd "$(dirname "$0")" || exit 1
MODELO="${ASISTENTE_MODELO:-qwen3:8b}"

# Python: el .venv si existe (Mac: bin/, Windows: Scripts/); si no, el del sistema.
if [[ -x .venv/bin/python ]]; then PY=".venv/bin/python"
elif [[ -x .venv/Scripts/python.exe ]]; then PY=".venv/Scripts/python.exe"
elif command -v python3 > /dev/null && python3 -c "import streamlit" 2> /dev/null; then PY="python3"
elif command -v python > /dev/null && python -c "import streamlit" 2> /dev/null; then PY="python"
else
  echo "❌ No encuentro un Python con streamlit. Creá el entorno con:  python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"
  exit 1
fi
export PYTHONUTF8=1

ia_responde() { curl -s -m 2 http://localhost:11434/api/tags > /dev/null; }

SIN_IA=false
if [[ "$1" == "--sin-ia" ]]; then SIN_IA=true; shift; fi   # lo que sigue va a streamlit (p. ej. --server.port 8502)

if [[ "$SIN_IA" != true ]]; then
  if ! command -v ollama > /dev/null; then
    echo "⚠️  Ollama no está instalado: la app anda igual, pero sin IA (en la Mac: brew install ollama)."
  else
    if ia_responde; then
      echo "✅ La IA (Ollama) ya estaba funcionando."
    else
      echo "⏳ Levantando la IA (Ollama)…"
      if command -v brew > /dev/null && brew services list 2> /dev/null | grep -q '^ollama'; then
        brew services start ollama > /dev/null
      else
        nohup ollama serve > "${TMPDIR:-/tmp}/ollama.log" 2>&1 &
      fi
      for _ in $(seq 1 30); do ia_responde && break; sleep 1; done
      if ia_responde; then echo "✅ IA levantada."; else echo "⚠️  Ollama no respondió: la app anda igual, sin IA."; fi
    fi
    if ia_responde; then
      if ! ollama list | awk 'NR>1 {print $1}' | grep -qx "$MODELO"; then
        echo "⏳ Falta el modelo $MODELO: descargándolo (5 GB, una sola vez)…"
        ollama pull "$MODELO"
      fi
      echo "⏳ Cargando $MODELO en memoria para que la primera consulta no tarde…"
      curl -s -m 120 http://localhost:11434/api/generate \
        -d "{\"model\": \"$MODELO\", \"prompt\": \"\", \"keep_alive\": \"60m\"}" > /dev/null \
        && echo "✅ Modelo listo." || echo "⚠️  No pude precargar el modelo (se carga en la primera consulta)."
    fi
  fi
fi

echo "🚀 Abriendo la app en el navegador (Ctrl+C para cerrarla)…"
# En la Mac, que no se suspenda mientras corre la app; en Windows caffeinate no existe y se omite.
if command -v caffeinate > /dev/null; then
  exec caffeinate -dims "$PY" -m streamlit run app.py "$@"
else
  exec "$PY" -m streamlit run app.py "$@"
fi
