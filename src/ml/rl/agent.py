# RL agent for adaptive security 
import numpy as np
from collections import deque
import random
import os

class QLearningAgent:
    def __init__(self, state_size, action_size, learning_rate=0.001, gamma=0.95):
        self.state_size = state_size
        self.action_size = action_size
        self.q_table = np.zeros((state_size, action_size))
        self.learning_rate = learning_rate
        self.gamma = gamma
        self.epsilon = 1.0
        self.epsilon_decay = 0.995
        self.epsilon_min = 0.01
        self.memory = deque(maxlen=2000)

    def act(self, state):
        """Select action based on epsilon-greedy policy."""
        if random.uniform(0, 1) < self.epsilon:
            return random.randrange(self.action_size)
        return np.argmax(self.q_table[state])

    def learn(self, state, action, reward, next_state, done):
        """Update Q-table using Q-learning formula."""
        target = reward + (1 - done) * self.gamma * np.max(self.q_table[next_state])
        self.q_table[state, action] += self.learning_rate * (target - self.q_table[state, action])

        if done:
            self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

    def save_q_table(self, path):
        """Save Q-table to file."""
        np.save(path, self.q_table)

    def load_q_table(self, path):
        """Load Q-table from file."""
        if os.path.exists(path):
            self.q_table = np.load(path)
        else:
            print(f"Q-table file not found at {path}")

