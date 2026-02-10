#!/bin/bash

# 🚀 START SCRIPT - Launches both backend and frontend servers

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║   🤖 AUTONOMOUS RESEARCH AGENT - STARTING...                  ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Color codes
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    print_warning "Virtual environment not found. Please run ./setup.sh first"
    exit 1
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    print_warning ".env file not found. Please configure API keys"
    exit 1
fi

print_info "Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi
print_success "Virtual environment activated"

echo ""
print_info "Starting services..."
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    print_info "Shutting down services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    print_success "Services stopped"
    exit 0
}

trap cleanup SIGINT SIGTERM

# Start backend in background
print_info "Starting backend server on port 8000..."
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
sleep 3
print_success "Backend server started (PID: $BACKEND_PID)"

# Start frontend in background
print_info "Starting frontend dev server on port 3000..."
cd frontend-next
npm run dev &
FRONTEND_PID=$!
cd ..
sleep 5
print_success "Frontend dev server started (PID: $FRONTEND_PID)"

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                 ✨ APPLICATION RUNNING!                       ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""
echo "  ${BLUE}Frontend Dashboard:${NC}  http://localhost:3000"
echo "  ${BLUE}Backend API:${NC}         http://localhost:8000"
echo "  ${BLUE}API Documentation:${NC}   http://localhost:8000/docs"
echo "  ${BLUE}WebSocket:${NC}           ws://localhost:8000/ws/research"
echo ""
print_info "Press Ctrl+C to stop all services"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
