#!/bin/bash

# Pixel Art Converter - Start Script
# This script sets up the environment and starts the Flask application

echo "🎨 Starting Pixel Art Converter..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    
    echo "📥 Installing dependencies..."
    source venv/bin/activate
    pip install Flask Pillow numpy scikit-learn flask-cors
else
    echo "✅ Virtual environment found"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if port 5001 is available, otherwise find an available port
PORT=5001
while lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null 2>&1; do
    echo "⚠️  Port $PORT is in use, trying port $((PORT+1))..."
    PORT=$((PORT+1))
done

echo "🚀 Starting server on port $PORT..."
echo "🌐 Open your browser and go to: http://localhost:$PORT"
echo "   (or http://127.0.0.1:$PORT)"
echo ""
echo "Press CTRL+C to stop the server"
echo "----------------------------------------"

# Start the Flask application
python3 -c "
import sys
sys.path.append('.')
from app import app
app.run(debug=True, host='0.0.0.0', port=$PORT)
"
