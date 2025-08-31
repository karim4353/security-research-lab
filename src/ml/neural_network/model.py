# Neural network architecture 
import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np

class BehaviorClassifier:
    def __init__(self, input_dim, hidden_dim=64):
        self.model = models.Sequential([
            layers.Dense(hidden_dim, activation='relu', input_shape=(input_dim,)),
            layers.Dense(hidden_dim // 2, activation='relu'),
            layers.Dense(1, activation='sigmoid')  # Binary classification (normal/anomalous)
        ])
        self.model.compile(
            optimizer='adam',
            loss='binary_crossentropy',
            metrics=['accuracy']
        )

    def forward(self, X):
        """Forward propagation for inference."""
        return self.model.predict(X, verbose=0)

    def train(self, X_train, y_train, epochs=10, batch_size=32):
        """Train the model using backpropagation."""
        self.model.fit(X_train, y_train, epochs=epochs, batch_size=batch_size, verbose=1)

    def save_model(self, path):
        """Save the trained model to the specified path."""
        self.model.save(path)

