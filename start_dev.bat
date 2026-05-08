@echo off
REM AURA Full Stack Development Server

echo 🚀 AURA Development Environment
echo ===============================

REM Check prerequisites
echo Checking prerequisites...

python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is required but not installed
    exit /b 1
)

node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is required but not installed
    exit /b 1
)

npm --version >nul 2>&1
if errorlevel 1 (
    echo ❌ npm is required but not installed
    exit /b 1
)

echo ✓ All prerequisites found

REM Setup backend environment
cd backend
if not exist ".env" (
    echo ⚠️  Creating .env from template...
    copy .env.example .env
    echo 📝 Please edit backend\.env with your Twilio credentials
)

REM Setup frontend environment
cd ..\frontend
if not exist ".env.local" (
    echo NEXT_PUBLIC_API_URL=http://localhost:8000 > .env.local
)
cd ..

echo.
echo Starting servers...
echo 🌐 Frontend: http://localhost:3000
echo 🔧 Backend:  http://localhost:8000
echo 📚 API Docs: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop servers
echo.

REM Start backend in background
start "AURA Backend" cmd /c "cd backend && python start_dev.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in background
start "AURA Frontend" cmd /c "cd frontend && start_dev.bat"

REM Keep the main window open
echo Both servers are starting in separate windows...
echo Close this window or press Ctrl+C to stop monitoring
pause