#!/usr/bin/env bash
# Levanta DOS copias de la app a la vez:
#   1. Completa, con la IA local (Ollama + qwen3:8b) y el solver que interpreta enunciados → http://localhost:8501
#   2. Solo calculadoras: sin IA y sin interpretar enunciados (calculadoras por tema, guía y teoría) → http://localhost:8502
#
#   ./levantar2.sh          (desde la carpeta del proyecto; o `bash levantar2.sh`)
#
# Anda en la Mac (zsh/bash) y en Windows con Git Bash. Para cortar las dos: Ctrl+C.
# Puertos: PUERTO_IA y PUERTO_CALC si los 8501/8502 están ocupados. SIN_NAVEGADOR=true: no abre el navegador.

cd "$(dirname "$0")" || exit 1
MODELO="${ASISTENTE_MODELO:-qwen3:8b}"
PUERTO_IA="${PUERTO_IA:-8501}"
PUERTO_CALC="${PUERTO_CALC:-8502}"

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

# --- IA (solo para la copia completa) ---
if ! command -v ollama > /dev/null; then
  echo "⚠️  Ollama no está instalado: la copia completa anda igual, pero sin IA."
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
    if ia_responde; then echo "✅ IA levantada."; else echo "⚠️  Ollama no respondió: la copia completa anda sin IA."; fi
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

# --- Las dos copias ---
STREAMLIT=("$PY" -m streamlit run app.py --server.headless "${SIN_NAVEGADOR:-false}")

# En la Mac, que no se suspenda mientras corre este script (caffeinate se corta solo cuando el script termina);
# en Windows no existe y se omite. Va aparte y no envolviendo a streamlit, así Ctrl+C cierra de verdad las dos copias.
command -v caffeinate > /dev/null && caffeinate -dims -w $$ &

echo "🚀 Copia completa (con IA):         http://localhost:$PUERTO_IA"
"${STREAMLIT[@]}" --server.port "$PUERTO_IA" &
PID_IA=$!

echo "🧮 Copia solo calculadoras (sin IA): http://localhost:$PUERTO_CALC"
APP_MODO=calculadoras "${STREAMLIT[@]}" --server.port "$PUERTO_CALC" &
PID_CALC=$!

cerrar() {
  echo; echo "⏹  Cerrando las dos copias…"
  kill "$PID_IA" "$PID_CALC" 2> /dev/null
  wait 2> /dev/null
  exit 0
}
trap cerrar INT TERM

echo "(Ctrl+C para cerrar las dos)"
wait
