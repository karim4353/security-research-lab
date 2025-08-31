# Training with backpropagation 
from model import BehaviorClassifier
import pandas as pd
import numpy as np
import os

def load_sample_data(data_dir):
    """Load dataset from CSV."""
    csv_path = os.path.join(data_dir, "sample_data.csv")
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Dataset not found at {csv_path}. Run generate_dataset.py first.")
    df = pd.read_csv(csv_path)
    X_train = df.iloc[:, :-1].values  # All columns except the label
    y_train = df["label"].values
    return X_train, y_train

def train_model():
    data_dir = "data/sample_traffic"
    model_dir = "data/models"
    os.makedirs(model_dir, exist_ok=True)

    X_train, y_train = load_sample_data(data_dir)
    classifier = BehaviorClassifier(input_dim=X_train.shape[1])
    classifier.train(X_train, y_train, epochs=10, batch_size=32)
    classifier.save_model(os.path.join(model_dir, "behavior_classifier.h5"))

if __name__ == "__main__":
    train_model()


