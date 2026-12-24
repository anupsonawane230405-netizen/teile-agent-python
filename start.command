#!/bin/bash
cd "$(dirname "$0")" || exit 1
if [ ! -f .venv/ready.txt ]; then
  echo "First start: installing. This can take a few minutes."
  PY=$(command -v python3.12 || command -v python3)
  "$PY" -m venv .venv && .venv/bin/python -m pip install -r requirements.txt && touch .venv/ready.txt || exit 1
fi
echo "Teile-Agent is starting. Keep this window open."
.venv/bin/python -m streamlit run app.py --server.showEmailPrompt false --server.address localhost
