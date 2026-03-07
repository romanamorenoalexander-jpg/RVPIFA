@echo off
REM VRPIFA Tournament Manager - Quick Start Script for Windows

echo.
echo ========================================
echo   VRPIFA Tournament Manager
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed.
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo Python found: 
python --version
echo.

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not installed.
    pause
    exit /b 1
)

echo Installing/Updating dependencies...
pip install -r requirements.txt
echo.

echo ========================================
echo   Starting VRPIFA Tournament Manager
echo ========================================
echo.
echo PWA ready for mobile installation
echo Access at: http://localhost:5000
echo.
echo Default admin credentials:
echo    Username: admin
echo    Password: admin123
echo.
echo To install on mobile:
echo    1. Open http://YOUR_IP:5000 on phone
echo    2. Chrome: Menu - Add to Home Screen
echo    3. Safari: Share - Add to Home Screen
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

REM Get local IP
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /C:"IPv4"') do set LOCAL_IP=%%a
set LOCAL_IP=%LOCAL_IP:~1%
echo Your local network address: http://%LOCAL_IP%:5000
echo.

REM Start the application
python app.py

pause
