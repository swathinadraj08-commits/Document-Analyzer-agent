@echo off
REM Quick Start Script for Document Summarizer Agent (Windows)

echo.
echo ==========================================
echo Document Summarizer Agent - Quick Start
echo ==========================================
echo.

REM Check Python version
echo Checking Python installation...
python --version >nul 2>&1 || (
    echo Python is required. Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

REM Navigate to backend
cd backend

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Check for .env file
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
    echo.
    echo WARNING: Edit .env and add your OpenRouter API key!
    echo Get a free key from: https://openrouter.ai/
    echo.
    pause
)

REM Start server
echo.
echo Starting server...
echo Server will be available at http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py
pause
