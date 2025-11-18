#!/usr/bin/env bash
set -x

# Install playwright browsers (no sudo needed)
python -m playwright install chromium

# Start the API
exec uvicorn main:app --host 0.0.0.0 --port $PORT
