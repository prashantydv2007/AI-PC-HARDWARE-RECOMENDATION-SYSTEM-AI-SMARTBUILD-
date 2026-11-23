@echo off
title AI SmartBuild - Web Dashboard (Streamlit)
echo ======================================================================
echo    AI SmartBuild: PC and Laptop Hardware Recommendation System
echo    Web Browser Dashboard (Streamlit)
echo ======================================================================
echo Launching Web Browser Application...
echo.

streamlit run app.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [!] Running with python -m streamlit instead...
    python -m streamlit run app.py
)

pause
