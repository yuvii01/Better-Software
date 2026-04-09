#!/bin/bash
# AstroTalk - Start both backend and frontend with concurrently
# Make sure you have Node.js and Python installed first!

echo ""
echo "╔════════════════════════════════════════╗"
echo "║        🌟 AstroTalk Development       ║"
echo "║  Running Backend + Frontend Together  ║"
echo "╚════════════════════════════════════════╝"
echo ""

# Check if node_modules exists in root
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
    echo ""
fi

# Check if backend virtual environment exists
if [ ! -d "backend/venv" ]; then
    echo "Setting up Python backend..."
    cd backend
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    cd ..
    echo ""
fi

# Check if frontend dependencies are installed
if [ ! -d "frontend/node_modules" ]; then
    echo "Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
    echo ""
fi

echo "Starting AstroTalk..."
echo ""
echo "🔮 Backend will run on: http://127.0.0.1:8000"
echo "🌐 Frontend will run on: http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

npm run dev
