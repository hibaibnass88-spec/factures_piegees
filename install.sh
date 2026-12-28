#!/usr/bin/env bash
# Installation en une commande (Linux / macOS)
set -euo pipefail
cd "$(dirname "$0")"
python3 -m venv venv
./venv/bin/python -m pip install --upgrade pip -q
./venv/bin/python -m pip install -r requirements.txt
if [ ! -f .env ]; then cp .env.example .env; fi
echo "Installation terminée. Renseignez GEMINI_API_KEY et MODEL_NAME dans .env."
echo "Vérification : ./venv/bin/python -m unittest discover -s tests -v"
