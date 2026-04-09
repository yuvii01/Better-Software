@echo off
REM AstroTalk - Start both backend and frontend with concurrently
REM Make sure you have Node.js installed first!

echo.
echo ╔════════════════════════════════════════╗
echo ║        🌟 AstroTalk Development       ║
echo ║  Running Backend + Frontend Together  ║
echo ╚════════════════════════════════════════╝
echo.

REM Check if node_modules exists in root
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
    echo.
)

REM Check if backend dependencies are installed
if not exist "backend\venv" (
    echo Setting up Python backend...
    cd backend
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt
    cd ..
    echo.
)

REM Check if frontend dependencies are installed
if not exist "frontend\node_modules" (
    echo Installing frontend dependencies...
    cd frontend
    call npm install
    cd ..
    echo.
)

echo Starting AstroTalk...
echo.
echo 🔮 Backend will run on: http://127.0.0.1:5000
echo 🌐 Frontend will run on: http://localhost:5173
echo.
echo Press Ctrl+C to stop both servers
echo.

call npm run dev

pause
