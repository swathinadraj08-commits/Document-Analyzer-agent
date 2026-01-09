#!/bin/bash
# Quick Start Script for Document Summarizer Agent

echo "=========================================="
echo "Document Summarizer Agent - Quick Start"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python installation..."
python3 --version || { echo "Python 3 is required"; exit 1; }

# Create virtual environment
echo "Creating virtual environment..."
cd backend
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate || . venv/Scripts/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Check for .env file
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your OpenRouter API key!"
    echo "   Get a free key from: https://openrouter.ai/"
    echo ""
    read -p "Press Enter once you've updated .env with your API key..."
fi

# Start server
echo ""
echo "Starting server..."
echo "Server will be available at http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
