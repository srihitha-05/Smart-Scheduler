#!/bin/bash
# Linux/Mac build script for Smart Job Scheduler

set -e

echo "==========================================="
echo "Smart Job Scheduler - Unix Build Script"
echo "==========================================="

# Download Crow if needed
if [ ! -f "backend/third_party/crow/include/crow.h" ]; then
    echo "Downloading Crow framework..."
    mkdir -p backend/third_party/crow/include
    curl -L -o backend/third_party/crow/include/crow.h \
        https://raw.githubusercontent.com/CrowCpp/Crow/master/include/crow.h
    echo "Crow downloaded successfully"
else
    echo "Crow already exists"
fi

# Create build directory
mkdir -p backend/build

# Configure with CMake
echo "Configuring with CMake..."
cd backend/build
cmake ..

# Build the project
echo "Building project..."
cmake --build . -j$(nproc 2>/dev/null || sysctl -n hw.ncpu 2>/dev/null || echo 4)

echo ""
echo "==========================================="
echo "Build successful!"
echo ""
echo "To run the backend:"
echo "  ./backend/build/scheduler"
echo ""
echo "To run the frontend (in a new terminal):"
echo "  cd frontend && python3 -m http.server 3000"
echo ""
echo "Then open http://localhost:3000 in your browser"
echo "==========================================="
