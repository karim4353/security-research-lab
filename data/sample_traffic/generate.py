import numpy as np
import pandas as pd
import os

def generate_dataset(num_samples=1000, num_features=10, output_path="data/sample_traffic/sample_data.csv"):
    """Generate a dataset with system/network metrics and binary labels."""
    np.random.seed(42)  # For reproducibility

    # Simulate features (e.g., CPU usage, memory, packet rate, etc.)
    data = np.random.rand(num_samples, num_features)  # Normal data (0-1 range)

    # Generate labels: 30% anomalous (1), 70% normal (0)
    labels = np.random.choice([0, 1], size=num_samples, p=[0.7, 0.3])

    # Amplify features for anomalous samples to simulate suspicious behavior
    for i in range(num_samples):
        if labels[i] == 1:
            data[i] *= np.random.uniform(1.5, 2.0)

    # Create DataFrame with feature columns and label
    columns = [f"feature{i+1}" for i in range(num_features)] + ["label"]
    df = pd.DataFrame(np.hstack((data, labels.reshape(-1, 1))), columns=columns)

    # Ensure output directory exists and save dataset as CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Dataset generated with {num_samples} samples at {output_path}")

if __name__ == "__main__":
    generate_dataset()
