#!/bin/bash

# NexGenSolution LMS - Quick Start Script

echo "🎓 NexGenSolution LMS - Quick Start"
echo "===================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "✅ pip3 found"

# Check if virtual environment exists, create if not
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Check if secrets.toml exists
if [ ! -f ".streamlit/secrets.toml" ]; then
    echo ""
    echo "⚠️  WARNING: .streamlit/secrets.toml not found!"
    echo ""
    echo "Please create .streamlit/secrets.toml with your Supabase credentials:"
    echo ""
    echo "SUPABASE_URL = \"your_supabase_url\""
    echo "SUPABASE_KEY = \"your_supabase_key\""
    echo ""
    echo "See SETUP.md for detailed instructions."
    echo ""
    read -p "Press Enter to continue anyway or Ctrl+C to exit..."
fi

# Run the application
echo ""
echo "🚀 Starting NexGenSolution LMS..."
echo "📱 The application will open in your browser"
echo "🛑 Press Ctrl+C to stop the server"
echo ""

streamlit run app.py
