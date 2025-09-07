#!/bin/bash
# Nano Banana Deployment Script

echo "🍌 Deploying Nano Banana..."

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️ .env file not found. Creating from template..."
    cp .env.example .env
    echo "🔧 Please edit .env file with your API keys:"
    echo "   - GEMINI_API_KEY (from https://aistudio.google.com)"
    echo "   - ELEVENLABS_API_KEY (from https://elevenlabs.io)"
    exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
if command -v uv &> /dev/null; then
    uv sync
else
    pip install -r requirements.txt
fi

# Run tests
echo "🧪 Running tests..."
python test_setup.py

if [ $? -eq 0 ]; then
    echo "🚀 Starting Nano Banana..."
    if command -v uv &> /dev/null; then
        uv run streamlit run main.py
    else
        streamlit run main.py
    fi
else
    echo "❌ Tests failed. Please fix issues before deploying."
    exit 1
fi
