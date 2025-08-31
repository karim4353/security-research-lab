# Main entry point 
from ml.neural_network.inference import run_inference
from ml.neural_network.generate_dataset import generate_dataset
from ml.rl.agent import QLearningAgent
from ml.rl.environment import NetworkEnvironment
import pandas as pd
import numpy as np
import os
import ctypes
import socket
import ssl
import threading


def start_temp_server():
    """Start a temporary server to receive sample data."""
    try:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(certfile="server.crt", keyfile="server.key")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.bind(("127.0.0.1", 4445))
            sock.listen(1)
            ssl_conn, addr = sock.accept()
            ssl_sock = context.wrap_socket(ssl_conn, server_side=True)
            data = ssl_sock.recv(4096).decode('utf-8')
            ssl_sock.close()
            return data
    except Exception as e:
        print(f"Server error: {e}")
        return None


def main():
    # Generate dataset if not exists
    dataset_path = "data/sample_traffic/sample_data.csv"
    if not os.path.exists(dataset_path):
        print("Generating dataset...")
        generate_dataset()

    # Sandbox detection
    lib_path = os.path.join("build", "sandbox_detect.dll" if os.name == "nt" else "libsandbox.so")
    if os.path.exists(lib_path):
        lib = ctypes.CDLL(lib_path)
        lib.is_sandbox.restype = ctypes.c_int
        is_sandbox = lib.is_sandbox()
        print("Sandbox Detection Result:", "Sandbox" if is_sandbox else "Not Sandbox")
    else:
        print("Error: Sandbox detection library not found. Run build.sh.")

    # Neural network inference with dataset
    model_path = "data/models/behavior_classifier.h5"
    df = pd.read_csv(dataset_path)
    X_test = df.iloc[:, :-1].values[:10]  # Use first 10 rows for demo
    if os.path.exists(model_path):
        predictions = run_inference(model_path, X_test)
        print("Neural Network Predictions (anomaly probabilities):", predictions)
    else:
        print(f"Error: Model not found at {model_path}. Run train.py.")

    # RL simulation
    env = NetworkEnvironment()
    agent = QLearningAgent(state_size=10, action_size=2)
    state = env.reset()
    for _ in range(100):
        action = agent.act(int(np.sum(state) % 10))
        next_state, reward, done = env.step(action)
        agent.learn(int(np.sum(state) % 10), action, reward, int(np.sum(next_state) % 10), done)
        state = next_state
        if done:
            break
    agent.save_q_table("data/models/q_table.npy")
    print("RL Training Complete.")

    # Optional network communication
    if os.path.exists("src/network/server.py"):
        print("Starting temporary server for sample data...")
        server_thread = threading.Thread(target=start_temp_server)
        server_thread.start()
        server_thread.join(timeout=2)
        print("Temporary server stopped.")


if __name__ == "__main__":
    main()

