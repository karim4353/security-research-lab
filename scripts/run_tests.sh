#!/bin/bash
set -e

echo "Running unit tests..."

python3 -m unittest discover -s tests -p "test_*.py"

echo "Tests complete."