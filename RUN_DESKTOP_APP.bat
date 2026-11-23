@echo off
title AI SmartBuild - PC and Laptop Recommendation System (Desktop App)
echo ======================================================================
echo    AI SmartBuild: PC and Laptop Hardware Recommendation System
echo    Course: Python 5.0CE202E02H - MRIIRS CSE AIML
echo ======================================================================
echo Launching Native Desktop GUI Application...
echo.

python desktop_gui.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [!] Running with 'py' launcher instead...
    py desktop_gui.py
)

pause
