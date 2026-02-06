@echo off
REM NexGenSolution LMS - Quick Start Script for Windows

echo.
echo 🎓 NexGenSolution LMS - Quick Start
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo ✅ Python found

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
    echo ✅ Virtual environment created
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt >nul 2>&1

if %errorlevel% equ 0 (
    echo ✅ Dependencies installed
) else (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

REM Check if secrets.toml exists
if not exist ".streamlit\secrets.toml" (
    echo.
    echo ⚠️  WARNING: .streamlit\secrets.toml not found!
    echo.
    echo Please create .streamlit\secrets.toml with your Supabase credentials:
    echo.
    echo SUPABASE_URL = "your_supabase_url"
    echo SUPABASE_KEY = "your_supabase_key"
    echo.
    echo See SETUP.md for detailed instructions.
    echo.
    pause
)

REM Run the application
echo.
echo 🚀 Starting NexGenSolution LMS...
echo 📱 The application will open in your browser
echo 🛑 Press Ctrl+C to stop the server
echo.

streamlit run app.py
