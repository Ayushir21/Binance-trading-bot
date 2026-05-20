@echo off
REM Quick Setup Script for Trading Bot (Windows)

echo ================================
echo Trading Bot - Setup Script
echo ================================
echo.

REM Check Python version
python --version

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo Next steps:
echo 1. Activate virtual environment:
echo    venv\Scripts\activate
echo.
echo 2. Run the bot:
echo    python cli.py -k YOUR_API_KEY -s YOUR_SECRET --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
echo.
echo 3. Check logs folder
echo    dir logs\
echo.
pause
