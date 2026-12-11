#!/bin/bash
# Double-click this file (Mac) to start the app. Needs Python 3 installed.
cd "$(dirname "$0")" || exit 1

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 was not found. Please install it from https://www.python.org/downloads/"
  read -r -p "Press Enter to close..."
  exit 1
fi

if [ ! -d ".venv" ]; then
  echo "First start: setting things up (about 30 seconds)..."
  python3 -m venv .venv || { read -r -p "Setup failed. Press Enter to close..."; exit 1; }
  .venv/bin/pip install -q -r requirements.txt || { read -r -p "Install failed. Press Enter to close..."; exit 1; }
fi

echo "Starting Showfinder at http://127.0.0.1:5001  (close this window or press Ctrl+C to stop)"
.venv/bin/python app.py
