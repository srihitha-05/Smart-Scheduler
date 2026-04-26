#!/usr/bin/env python3
"""
Setup script for Smart Job Scheduler
Downloads required dependencies and prepares the build environment
"""

import os
import urllib.request
import ssl
import sys

def download_crow():
    """Download Crow header-only library"""
    crow_dir = "backend/third_party/crow/include"
    crow_url = "https://raw.githubusercontent.com/CrowCpp/Crow/master/include/crow.h"
    crow_path = f"{crow_dir}/crow.h"
    
    if os.path.exists(crow_path):
        print("✓ Crow already downloaded")
        return
    
    os.makedirs(crow_dir, exist_ok=True)
    
    print("Downloading Crow framework...")
    try:
        # Create SSL context that allows us to download
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        urllib.request.urlretrieve(crow_url, crow_path)
        print("✓ Crow downloaded successfully")
    except Exception as e:
        print(f"✗ Error downloading Crow: {e}")
        print("Please manually download crow.h from https://github.com/CrowCpp/Crow")
        sys.exit(1)

def check_cmake():
    """Check if CMake is installed"""
    if os.system("cmake --version") != 0:
        print("✗ CMake not found. Please install CMake 3.10 or higher")
        print("  Windows: https://cmake.org/download/")
        print("  macOS: brew install cmake")
        print("  Linux: sudo apt-get install cmake")
        sys.exit(1)
    print("✓ CMake found")

def build_backend():
    """Build the C++ backend"""
    print("\nBuilding backend...")
    
    build_dir = "backend/build"
    os.makedirs(build_dir, exist_ok=True)
    
    # Configure
    print("Configuring with CMake...")
    ret = os.system(f"cd {build_dir} && cmake ..")
    if ret != 0:
        print("✗ CMake configuration failed")
        sys.exit(1)
    
    # Build
    print("Building project...")
    ret = os.system(f"cd {build_dir} && cmake --build .")
    if ret != 0:
        print("✗ Build failed")
        sys.exit(1)
    
    print("✓ Backend built successfully")

def print_usage():
    """Print usage instructions"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║           Smart Job Scheduler Setup Complete!                 ║
╚══════════════════════════════════════════════════════════════╝

To start the application:

1. Start the backend server:
   Windows: backend\\build\\Debug\\scheduler.exe
   Linux/Mac: ./backend/build/scheduler

2. Start the frontend (in a new terminal):
   cd frontend
   python -m http.server 3000

3. Open your browser to: http://localhost:3000

API Endpoints:
  - GET  http://localhost:8080/          (Health check)
  - POST http://localhost:8080/schedule/greedy
  - POST http://localhost:8080/schedule/dp
  - POST http://localhost:8080/schedule/compare

""")

def main():
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║          Smart Job Scheduler - Setup Script                  ║")
    print("╚══════════════════════════════════════════════════════════════╝\n")
    
    # Download dependencies
    download_crow()
    
    # Check build tools
    check_cmake()
    
    # Build
    try:
        build_backend()
        print_usage()
    except SystemExit:
        print("\nSetup completed with errors. Please fix them and try again.")

if __name__ == "__main__":
    main()
