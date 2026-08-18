@echo off
echo ===========================================
echo   Setting up Zyre Moderation Bot...
echo ===========================================

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH.
    pause
    exit /b 1
)

if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing requirements...
python -m pip install --upgrade pip
pip install -r requirements.txt

if not exist "database" mkdir database
if not exist "backups" mkdir backups

if not exist ".env" (
    echo Creating .env from .env.example...
    copy .env.example .env
    echo Please edit .env with your Discord Bot Token and Boss ID!
)

echo.
echo Setup complete! Run 'venv\Scripts\activate ^&^& python main.py' to start.
pause
