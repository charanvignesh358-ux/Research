@echo off
REM ============================================================
REM  AUTONOMOUS RESEARCH AGENT - WINDOWS SETUP
REM ============================================================

echo ===============================================================
echo    AUTONOMOUS RESEARCH AGENT - SETUP
echo    Production-Ready Multi-Agent Research System
echo ===============================================================
echo.

REM Step 1: Check Python
echo [1/10] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found! Please install Python 3.10+
    pause
    exit /b 1
)
echo [OK] Python found
echo.

REM Step 2: Check Node.js
echo [2/10] Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js not found! Please install Node.js 18+
    pause
    exit /b 1
)
echo [OK] Node.js found
echo.

REM Step 3: Create virtual environment
echo [3/10] Creating Python virtual environment...
if exist venv (
    echo [WARNING] Virtual environment already exists. Skipping...
) else (
    python -m venv venv
    echo [OK] Virtual environment created
)
echo.

REM Step 4: Activate virtual environment
echo [4/10] Activating virtual environment...
call venv\Scripts\activate
echo [OK] Virtual environment activated
echo.

REM Step 5: Upgrade pip
echo [5/10] Upgrading pip...
python -m pip install --upgrade pip --quiet
echo [OK] pip upgraded
echo.

REM Step 6: Install Python dependencies
echo [6/10] Installing Python dependencies (this may take a few minutes)...
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install Python dependencies
    pause
    exit /b 1
)
echo [OK] Python dependencies installed
echo.

REM Step 7: Check for .env file
echo [7/10] Checking environment configuration...
if exist .env (
    echo [OK] .env file found
) else (
    echo [WARNING] .env file not found. Creating from template...
    if exist .env.example (
        copy .env.example .env >nul
        echo [OK] .env file created from template
        echo.
        echo [IMPORTANT] Please edit .env and add your API keys:
        echo   - OPENAI_API_KEY=sk-...
        echo   - TAVILY_API_KEY=tvly-... (optional)
        echo.
    ) else (
        echo [ERROR] .env.example not found. Please create .env manually
    )
)
echo.

REM Step 8: Install frontend dependencies
echo [8/10] Installing frontend dependencies...
cd frontend-next
if exist node_modules (
    echo [WARNING] node_modules already exists. Skipping...
) else (
    call npm install --silent
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install frontend dependencies
        cd ..
        pause
        exit /b 1
    )
    echo [OK] Frontend dependencies installed
)
cd ..
echo.

REM Step 9: Create ChromaDB directory
echo [9/10] Preparing vector database...
if exist chroma_db (
    echo [WARNING] ChromaDB directory exists. Keeping existing data...
) else (
    mkdir chroma_db
    echo [OK] ChromaDB directory created
)
echo.

REM Step 10: Verify configuration
echo [10/10] Running system verification...
findstr "OPENAI_API_KEY=sk-" .env >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] OpenAI API key configured
    set CONFIG_OK=1
) else (
    echo [ERROR] OpenAI API key not configured in .env
    set CONFIG_OK=0
)
echo.

REM Final summary
echo ===============================================================
echo                   SETUP COMPLETE!
echo ===============================================================
echo.

if %CONFIG_OK% equ 0 (
    echo [WARNING] Setup complete with warnings. Please configure API keys in .env
    echo.
    echo Steps to complete setup:
    echo   1. Edit .env file and add your OpenAI API key
    echo   2. Optional: Add Tavily API key for better search results
    echo   3. Run start.bat to launch the application
) else (
    echo [SUCCESS] All systems ready! You can now start the application.
    echo.
    echo To start the application, run: start.bat
    echo.
    echo Access the application:
    echo   Frontend:  http://localhost:3000
    echo   Backend:   http://localhost:8000
    echo   API Docs:  http://localhost:8000/docs
)

echo.
echo For detailed documentation, see:
echo   - README.md - Complete usage guide
echo   - ARCHITECTURE.md - Technical architecture
echo.
pause
