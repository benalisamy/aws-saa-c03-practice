@echo off
title AWS SAA-C03 Practice
echo ===================================================
echo   Launching AWS SAA-C03 Practice Exam Engine
echo ===================================================
echo.
cd /d "%~dp0"
echo Starting local web server...
npm run dev
pause
