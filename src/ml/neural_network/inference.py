# Inference (forward propagation) 
from model import BehaviorClassifier
import tensorflow as tf
import numpy as np
import os

def load_model(path):
    """Load a trained Keras model from the specified path."""
    return tf.keras.models.load_model(path)

def run_inference(model_path, X_test):
    """Load the model and run inference on the test data."""
    classifier = BehaviorClassifier(input_dim=10)
    classifier.model = load_model(model_path)
    predictions = classifier.forward(X_test)
    return predictions

if __name__ == "__main__":
    model_path = "data/models/behavior_classifier.h5"
    X_test = np.random.rand(10, 10)  # Example test data

    if os.path.exists(model_path):
        predictions = run_inference(model_path, X_test)
        print("Predictions (probability of anomaly):", predictions)
    else:
        print(f"Error: Model not found at {model_path}. Run train.py first.")

