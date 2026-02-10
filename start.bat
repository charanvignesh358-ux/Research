@echo off
REM ============================================================
REM  START SCRIPT - Launches both backend and frontend servers
REM ============================================================

echo ===============================================================
echo    AUTONOMOUS RESEARCH AGENT - STARTING...
echo ===============================================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo [ERROR] Virtual environment not found. Please run setup.bat first
    pause
    exit /b 1
)

REM Check if .env exists
if not exist .env (
    echo [ERROR] .env file not found. Please configure API keys
    pause
    exit /b 1
)

echo [INFO] Activating virtual environment...
call venv\Scripts\activate
echo [OK] Virtual environment activated
echo.

echo [INFO] Starting services...
echo.

REM Start backend in a new window
echo [INFO] Starting backend server on port 8000...
start "Research Agent Backend" cmd /k "venv\Scripts\activate && uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload"
timeout /t 5 /nobreak >nul
echo [OK] Backend server started
echo.

REM Start frontend in a new window
echo [INFO] Starting frontend dev server on port 3000...
start "Research Agent Frontend" cmd /k "cd frontend-next && npm run dev"
timeout /t 5 /nobreak >nul
echo [OK] Frontend dev server started
echo.

echo ===============================================================
echo                 APPLICATION RUNNING!
echo ===============================================================
echo.
echo   Frontend Dashboard:  http://localhost:3000
echo   Backend API:         http://localhost:8000
echo   API Documentation:   http://localhost:8000/docs
echo   WebSocket:           ws://localhost:8000/ws/research
echo.
echo Both servers are running in separate windows.
echo Close those windows or press Ctrl+C to stop the servers.
echo.
pause
