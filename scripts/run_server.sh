#!/bin/bash
set -e

echo "Starting server..."

# Check if server.py exists in src/network
if [ -f "src/network/server.py" ]; then
    python3 src/network/server.py
else
    echo "Warning: src/network/server.py not found. Using research-only/server.py for lab study."
    python3 research-only/server.py
fi