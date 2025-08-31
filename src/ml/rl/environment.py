# Simulated lab environment 
import numpy as np

class NetworkEnvironment:
    def __init__(self):
        self.state_size = 10  # Example: 10 features (e.g., packet rate, CPU usage)
        self.action_size = 2  # Example actions: 0 = allow, 1 = block
        self.state = np.zeros(self.state_size)
        self.max_steps = 100
        self.current_step = 0

    def reset(self):
        """Reset environment to initial state."""
        self.state = np.zeros(self.state_size)
        self.current_step = 0
        return self.state

    def step(self, action):
        """Simulate one step in the environment."""
        self.current_step += 1
        
        # Simulate network behavior: higher packet rate increases anomaly score
        packet_rate = np.random.rand() * 10  # Range: 0-10 packets/sec
        self.state = np.random.rand(self.state_size) * packet_rate
        
        # Reward: positive for correct action (block high traffic, allow low traffic)
        reward = 1.0 if (action == 1 and packet_rate > 5) or (action == 0 and packet_rate <= 5) else -1.0
        
        done = self.current_step >= self.max_steps
        
        return self.state, reward, done

