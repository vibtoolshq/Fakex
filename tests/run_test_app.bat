@echo off
title Fakex Studio - Live Persona & Bio-Data Lab
echo ========================================================
echo         Fakex Studio - Production GUI Test App
echo ========================================================
echo.
echo Launching Fakex Studio Desktop App...
echo.

:: Ensure current working directory is the tests folder
cd /d "%~dp0"

:: Set PYTHONPATH to src folder so fakex module is always resolved
set PYTHONPATH=%~dp0..\src;%PYTHONPATH%

:: Launch the Tkinter GUI App
python gui_app.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Fakex Studio encountered an issue while running.
    pause
)

