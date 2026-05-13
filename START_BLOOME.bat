@echo off
REM Bloome E-commerce Launcher
echo.
echo 🌸 Starting Bloome E-commerce...
echo.

cd /d "%~dp0"

REM Activate virtual environment if it exists
if exist venv (
    call venv\Scripts\activate.bat
) else (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Installing dependencies...
    pip install -q -r requirements.txt
)

REM Initialize database if needed
if not exist bloome.db (
    echo Initializing database...
    python init_db.py
)

echo.
echo ✅ Bloome is starting...
echo 📱 Open your browser and go to: http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the server using the project directory explicitly
python -m uvicorn main:app --app-dir "%~dp0" --host 127.0.0.1 --port 8000 --reload

pause
