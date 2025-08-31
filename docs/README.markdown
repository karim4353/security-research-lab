# Network Security Analyzer
A lab-based security research tool for analyzing network and system behavior using machine learning. This project is designed for controlled environments only and adheres to ethical guidelines.

## Setup
1. Install Python dependencies: `pip install -r requirements.txt`
2. Build C client: `cmake . && make`
3. Run server: `python src/main.py`
4. See `docs/ethics.md` for usage restrictions.

## Features
- Neural network for anomaly detection (backpropagation, forward propagation).
- Reinforcement learning for adaptive security policies.
- Secure TLS-based client-server communication (optional).
- Sandbox detection analysis for research purposes.

## Lab Use Only
The `research-only` directory contains unmodified code for study. Do not use outside a controlled lab.