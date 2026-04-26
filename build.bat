@echo off
REM Windows build script for Smart Job Scheduler

echo ===========================================
echo Smart Job Scheduler - Windows Build Script
echo ===========================================

REM Download Crow if needed
if not exist "backend\third_party\crow\include\crow.h" (
    echo Downloading Crow framework...
    if not exist "backend\third_party\crow\include" mkdir backend\third_party\crow\include
    
    powershell -Command "Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/CrowCpp/Crow/master/include/crow.h' -OutFile 'backend\third_party\crow\include\crow.h'"
    
    if exist "backend\third_party\crow\include\crow.h" (
        echo Crow downloaded successfully
    ) else (
        echo Failed to download Crow. Please download manually from:
        echo https://github.com/CrowCpp/Crow
        pause
        exit /b 1
    )
) else (
    echo Crow already exists
)

REM Create build directory
if not exist "backend\build" mkdir backend\build

REM Configure with CMake
echo Configuring with CMake...
cd backend\build
cmake .. -G "Visual Studio 17 2022" -A x64

if errorlevel 1 (
    echo CMake configuration failed!
    pause
    exit /b 1
)

REM Build the project
echo Building project...
cmake --build . --config Release

if errorlevel 1 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo ===========================================
echo Build successful!
echo.
echo To run the backend:
echo   backend\build\Release\scheduler.exe
echo.
echo To run the frontend (in a new terminal):
echo   cd frontend
echo   python -m http.server 3000
echo.
echo Then open http://localhost:3000 in your browser
echo ===========================================
pause
