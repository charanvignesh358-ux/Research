@echo off
REM ==========================================
REM Autonomous Research Agent - GitHub Push
REM Repository: charanvignesh358-ux/Research
REM ==========================================

echo ==========================================
echo Pushing to GitHub Repository
echo ==========================================
echo.

REM Navigate to project directory
cd /d "C:\Users\HP\OneDrive\Desktop\Autonomous Research Agent with Advanced UI + Top-K Retrieval"
echo Current directory: %CD%
echo.

REM Check if Git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Git is not installed!
    echo Please install Git from: https://git-scm.com/downloads
    pause
    exit /b 1
)
echo [OK] Git is installed
echo.

REM Initialize Git repository if not already done
if not exist .git (
    echo Initializing Git repository...
    git init
    echo [OK] Git repository initialized
    echo.
) else (
    echo [INFO] Git repository already exists
    echo.
)

REM Configure Git user (if not already configured)
echo Configuring Git user...
git config user.name "charanvignesh358-ux"
git config user.email "charanvignesh358@users.noreply.github.com"
echo [OK] Git user configured
echo.

REM Check current status
echo Checking Git status...
git status --short
echo.

REM Add all files
echo Adding all files to Git...
git add .
if errorlevel 1 (
    echo [ERROR] Failed to add files
    pause
    exit /b 1
)
echo [OK] All files added
echo.

REM Commit changes
echo Creating commit...
git commit -m "Initial commit: Autonomous Research Agent with Multi-Agent RAG System"
if errorlevel 1 (
    echo [INFO] No changes to commit or commit already exists
)
echo [OK] Commit created
echo.

REM Set main branch
echo Setting branch to main...
git branch -M main
echo [OK] Branch set to main
echo.

REM Add remote repository
echo Adding remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/charanvignesh358-ux/Research.git
if errorlevel 1 (
    echo [ERROR] Failed to add remote
    pause
    exit /b 1
)
echo [OK] Remote repository added
echo.

REM Push to GitHub
echo ==========================================
echo Pushing to GitHub...
echo ==========================================
echo.
echo You may be prompted for your GitHub credentials.
echo.
echo If you have 2FA enabled, you'll need a Personal Access Token instead of password.
echo Create one at: https://github.com/settings/tokens
echo.

git push -u origin main --force
if errorlevel 1 (
    echo.
    echo [ERROR] Push failed!
    echo.
    echo Common solutions:
    echo 1. If authentication failed, create a Personal Access Token at:
    echo    https://github.com/settings/tokens
    echo.
    echo 2. Use the token as your password when prompted
    echo.
    echo 3. Or configure Git credential helper:
    echo    git config --global credential.helper wincred
    echo.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo SUCCESS! Project pushed to GitHub
echo ==========================================
echo.
echo Your repository is now live at:
echo https://github.com/charanvignesh358-ux/Research
echo.
echo Next steps:
echo 1. Visit your repository on GitHub
echo 2. Add a description
echo 3. Add topics/tags for better discoverability
echo 4. Share your amazing work!
echo.

pause
