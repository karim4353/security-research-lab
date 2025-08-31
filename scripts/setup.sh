#!/bin/bash
set -e

echo "Setting up Security Research Lab environment..."

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is required. Please install it."
    exit 1
fi

# Check for pip
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip3 is required. Please install it."
    exit 1
fi

# Install Python dependencies
pip3 install -r requirements.txt

# Check for CMake
if ! command -v cmake &> /dev/null; then
    echo "Error: CMake is required. Install it using your package manager (e.g., apt, brew)."
    exit 1
fi

# Check for OpenSSL (required for server.py in research-only)
if ! command -v openssl &> /dev/null; then
    echo "Error: OpenSSL is required. Install from:"
    echo "Windows: https://slproweb.com/products/Win32OpenSSL.html"
    echo "Linux/macOS: Use package manager (e.g., apt install openssl, brew install openssl)"
    exit 1
fi

echo "Environment setup complete."