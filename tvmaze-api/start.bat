@echo off
REM Double-click this file (Windows) to start the app. Needs Python 3 installed.
cd /d "%~dp0"

where py >nul 2>nul && (set PY=py) || (set PY=python)
%PY% --version >nul 2>nul || (
  echo Python 3 was not found. Please install it from https://www.python.org/downloads/
  pause
  exit /b 1
)

if not exist .venv (
  echo First start: setting things up, about 30 seconds...
  %PY% -m venv .venv || (echo Setup failed. & pause & exit /b 1)
  .venv\Scripts\pip install -q -r requirements.txt || (echo Install failed. & pause & exit /b 1)
)

echo Starting Showfinder at http://127.0.0.1:5001  (close this window to stop)
.venv\Scripts\python app.py
pause
