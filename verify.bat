@echo off
REM Installs everything in a virtual environment, runs all tests and saves the output.
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
if not exist .venv ( python -m venv .venv || goto :error )
call .venv\Scripts\activate.bat
python -m pip install -q -r requirements.txt || goto :error
python --version > verify_report.txt
python -m pytest -q >> verify_report.txt 2>&1
set RESULT=%errorlevel%
python scripts\evaluate_nlp.py >> verify_report.txt 2>&1
type verify_report.txt
if "%RESULT%"=="0" (echo ALL TESTS PASSED) else (echo SOME TESTS FAILED)
pause
exit /b %RESULT%
:error
echo Setup failed. Check that Python is installed and you are online.
pause
exit /b 1
