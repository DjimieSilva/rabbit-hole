@echo off
echo.
echo   THE INFINITE CORRIDOR
echo   Prof. Chen Jiang -- 2019-2021
echo.
echo   Starting local server...
echo.

cd /d "%~dp0"

python start-server.py
if errorlevel 1 (
    python3 start-server.py
)
if errorlevel 1 (
    echo.
    echo   ERROR: Python not found.
    echo   Please install Python from https://python.org
    echo.
    pause
)
