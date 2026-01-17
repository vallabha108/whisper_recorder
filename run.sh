#!/bin/bash
# Quick run script for macOS/Linux

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "uv not found. Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

# Check if portaudio is installed (macOS only)
if [[ "$OSTYPE" == "darwin"* ]]; then
    if ! brew list portaudio &> /dev/null; then
        echo "portaudio not found. Installing with Homebrew..."
        brew install portaudio
    fi
fi

# Sync dependencies
echo "Installing dependencies..."
uv sync

# Run the application
echo "Starting Audio Transcriber..."
uv run python transcriber_app.py
