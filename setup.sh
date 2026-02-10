#!/bin/bash

# 🚀 AUTONOMOUS RESEARCH AGENT - QUICK SETUP SCRIPT
# This script automates the setup process for the research agent system

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║   🤖 AUTONOMOUS RESEARCH AGENT - SETUP                        ║"
echo "║   Production-Ready Multi-Agent Research System                ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

# Check if running on Windows (Git Bash, WSL, or Cygwin)
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" || "$OSTYPE" == "win32" ]]; then
    IS_WINDOWS=true
    print_info "Detected Windows environment"
else
    IS_WINDOWS=false
    print_info "Detected Unix-like environment"
fi

# Step 1: Check Python version
echo ""
print_info "Step 1: Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    print_success "Python $PYTHON_VERSION found"
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
    print_success "Python $PYTHON_VERSION found"
    PYTHON_CMD="python"
else
    print_error "Python not found! Please install Python 3.10 or higher."
    exit 1
fi

# Check if Python version is 3.10+
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
if [ "$PYTHON_MAJOR" -lt 3 ] || [ "$PYTHON_MAJOR" -eq 3 -a "$PYTHON_MINOR" -lt 10 ]; then
    print_error "Python 3.10+ required. Found version $PYTHON_VERSION"
    exit 1
fi

# Step 2: Check Node.js version
echo ""
print_info "Step 2: Checking Node.js installation..."
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version 2>&1)
    print_success "Node.js $NODE_VERSION found"
else
    print_error "Node.js not found! Please install Node.js 18 or higher."
    exit 1
fi

# Step 3: Create virtual environment
echo ""
print_info "Step 3: Creating Python virtual environment..."
if [ -d "venv" ]; then
    print_warning "Virtual environment already exists. Skipping..."
else
    $PYTHON_CMD -m venv venv
    print_success "Virtual environment created"
fi

# Step 4: Activate virtual environment
echo ""
print_info "Step 4: Activating virtual environment..."
if [ "$IS_WINDOWS" = true ]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi
print_success "Virtual environment activated"

# Step 5: Upgrade pip
echo ""
print_info "Step 5: Upgrading pip..."
pip install --upgrade pip --quiet
print_success "pip upgraded"

# Step 6: Install Python dependencies
echo ""
print_info "Step 6: Installing Python dependencies (this may take a few minutes)..."
pip install -r requirements.txt --quiet
if [ $? -eq 0 ]; then
    print_success "Python dependencies installed"
else
    print_error "Failed to install Python dependencies"
    exit 1
fi

# Step 7: Check for .env file
echo ""
print_info "Step 7: Checking environment configuration..."
if [ -f ".env" ]; then
    print_success ".env file found"
else
    print_warning ".env file not found. Creating from template..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        print_success ".env file created from template"
        print_warning "IMPORTANT: Please edit .env and add your API keys:"
        print_warning "  - OPENAI_API_KEY=sk-..."
        print_warning "  - TAVILY_API_KEY=tvly-... (optional)"
    else
        print_error ".env.example not found. Please create .env manually"
    fi
fi

# Step 8: Install frontend dependencies
echo ""
print_info "Step 8: Installing frontend dependencies..."
cd frontend-next
if [ -d "node_modules" ]; then
    print_warning "node_modules already exists. Skipping..."
else
    npm install --silent
    if [ $? -eq 0 ]; then
        print_success "Frontend dependencies installed"
    else
        print_error "Failed to install frontend dependencies"
        cd ..
        exit 1
    fi
fi
cd ..

# Step 9: Verify ChromaDB directory
echo ""
print_info "Step 9: Preparing vector database..."
if [ -d "chroma_db" ]; then
    print_warning "ChromaDB directory exists. Keeping existing data..."
else
    mkdir -p chroma_db
    print_success "ChromaDB directory created"
fi

# Step 10: Run system check
echo ""
print_info "Step 10: Running system verification..."

# Check if .env has API keys
if grep -q "OPENAI_API_KEY=sk-" .env; then
    print_success "OpenAI API key configured"
else
    print_error "OpenAI API key not configured in .env"
    MISSING_CONFIG=true
fi

if grep -q "TAVILY_API_KEY=tvly-" .env; then
    print_success "Tavily API key configured"
else
    print_warning "Tavily API key not configured (optional but recommended)"
fi

# Final summary
echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                    🎉 SETUP COMPLETE!                         ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

if [ "${MISSING_CONFIG}" = true ]; then
    print_warning "Setup complete with warnings. Please configure API keys in .env"
    echo ""
    print_info "Steps to complete setup:"
    echo "  1. Edit .env file and add your OpenAI API key"
    echo "  2. (Optional) Add Tavily API key for better search results"
    echo "  3. Run the start script: ./start.sh"
else
    print_success "All systems ready! You can now start the application."
    echo ""
    print_info "To start the application:"
    echo ""
    echo "  ${BLUE}Option 1 - Use start script:${NC}"
    echo "    ./start.sh"
    echo ""
    echo "  ${BLUE}Option 2 - Manual start:${NC}"
    echo "    Terminal 1: uvicorn backend.app.main:app --reload"
    echo "    Terminal 2: cd frontend-next && npm run dev"
    echo ""
    echo "  ${BLUE}Access the application:${NC}"
    echo "    Frontend: http://localhost:3000"
    echo "    Backend API: http://localhost:8000"
    echo "    API Docs: http://localhost:8000/docs"
fi

echo ""
print_info "For detailed documentation, see:"
echo "  - README.md - Complete usage guide"
echo "  - ARCHITECTURE.md - Technical architecture details"
echo ""

# Deactivate virtual environment (optional)
# deactivate
