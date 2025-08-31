#!/bin/bash
set -e

echo "Building C components..."

# Create build directory
mkdir -p build
cd build

# Run CMake
cmake ..

# Build
make

echo "Build complete. Executables are in the build/ directory."