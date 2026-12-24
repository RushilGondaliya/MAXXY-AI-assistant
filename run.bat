@echo off
title Starting MAXXY AI Assistant
echo ======================================================
echo           MAXXY AI Voice & Desktop Assistant
echo ======================================================
echo.

IF EXIST "envmaxxy\Scripts\python.exe" (
    echo Starting using local virtual environment...
    ".\envmaxxy\Scripts\python.exe" main.py
) ELSE (
    echo Starting using system Python...
    python main.py
)

pause
