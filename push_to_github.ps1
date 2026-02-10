# ==========================================
# Autonomous Research Agent - GitHub Push
# Repository: charanvignesh358-ux/Research
# ==========================================

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Pushing to GitHub Repository" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

$ProjectPath = "C:\Users\HP\OneDrive\Desktop\Autonomous Research Agent with Advanced UI + Top-K Retrieval"

# Navigate to project directory
Set-Location -Path $ProjectPath
Write-Host "Current directory: $(Get-Location)" -ForegroundColor Green
Write-Host ""

# Check if Git is installed
try {
    $gitVersion = git --version
    Write-Host "[OK] $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Git is not installed!" -ForegroundColor Red
    Write-Host "Please install Git from: https://git-scm.com/downloads" -ForegroundColor Red
    pause
    exit 1
}
Write-Host ""

# Initialize Git repository if not already done
if (-not (Test-Path ".git")) {
    Write-Host "Initializing Git repository..." -ForegroundColor Yellow
    git init
    Write-Host "[OK] Git repository initialized" -ForegroundColor Green
    Write-Host ""
} else {
    Write-Host "[INFO] Git repository already exists" -ForegroundColor Cyan
    Write-Host ""
}

# Configure Git user
Write-Host "Configuring Git user..." -ForegroundColor Yellow
git config user.name "charanvignesh358-ux"
git config user.email "charanvignesh358@users.noreply.github.com"
Write-Host "[OK] Git user configured" -ForegroundColor Green
Write-Host ""

# Check current status
Write-Host "Checking Git status..." -ForegroundColor Yellow
git status --short
Write-Host ""

# Add all files
Write-Host "Adding all files to Git..." -ForegroundColor Yellow
git add .
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] All files added" -ForegroundColor Green
} else {
    Write-Host "[ERROR] Failed to add files" -ForegroundColor Red
    pause
    exit 1
}
Write-Host ""

# Commit changes
Write-Host "Creating commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Autonomous Research Agent with Multi-Agent RAG System"
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Commit created" -ForegroundColor Green
} else {
    Write-Host "[INFO] No changes to commit or commit already exists" -ForegroundColor Cyan
}
Write-Host ""

# Set main branch
Write-Host "Setting branch to main..." -ForegroundColor Yellow
git branch -M main
Write-Host "[OK] Branch set to main" -ForegroundColor Green
Write-Host ""

# Add remote repository
Write-Host "Adding remote repository..." -ForegroundColor Yellow
git remote remove origin 2>$null
git remote add origin https://github.com/charanvignesh358-ux/Research.git
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Remote repository added" -ForegroundColor Green
} else {
    Write-Host "[ERROR] Failed to add remote" -ForegroundColor Red
    pause
    exit 1
}
Write-Host ""

# Push to GitHub
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Pushing to GitHub..." -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "You may be prompted for your GitHub credentials." -ForegroundColor Yellow
Write-Host ""
Write-Host "If you have 2FA enabled, you'll need a Personal Access Token instead of password." -ForegroundColor Yellow
Write-Host "Create one at: https://github.com/settings/tokens" -ForegroundColor Yellow
Write-Host ""

git push -u origin main --force

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host "SUCCESS! Project pushed to GitHub" -ForegroundColor Green
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Your repository is now live at:" -ForegroundColor White
    Write-Host "https://github.com/charanvignesh358-ux/Research" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor White
    Write-Host "1. Visit your repository on GitHub" -ForegroundColor Gray
    Write-Host "2. Add a description" -ForegroundColor Gray
    Write-Host "3. Add topics/tags for better discoverability" -ForegroundColor Gray
    Write-Host "4. Share your amazing work!" -ForegroundColor Gray
    Write-Host ""
} else {
    Write-Host ""
    Write-Host "[ERROR] Push failed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Common solutions:" -ForegroundColor Yellow
    Write-Host "1. If authentication failed, create a Personal Access Token at:" -ForegroundColor White
    Write-Host "   https://github.com/settings/tokens" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "2. Use the token as your password when prompted" -ForegroundColor White
    Write-Host ""
    Write-Host "3. Or configure Git credential helper:" -ForegroundColor White
    Write-Host "   git config --global credential.helper wincred" -ForegroundColor Cyan
    Write-Host ""
}

pause
