@echo off
REM Quick run script for Windows

REM Check if uv is installed
where uv >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo uv not found. Please install it first:
    echo powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
    pause
    exit /b 1
)

REM Sync dependencies
echo Installing dependencies...
uv sync

REM Run the application
echo Starting Audio Transcriber...
uv run python transcriber_app.py
