@echo off
REM One-click start on Windows: creates a virtual environment, installs packages, runs the app.
cd /d "%~dp0"
if not exist .venv ( python -m venv .venv || goto :error )
call .venv\Scripts\activate.bat
python -m pip install -q -r requirements.txt || goto :error
if not exist .env copy .env.example .env >nul
echo Open http://127.0.0.1:5000 in Chrome or Edge
python app.py
goto :eof
:error
echo Setup failed. Check that Python is installed and you are online.
pause
