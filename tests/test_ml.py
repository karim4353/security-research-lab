# Test ML components 
import unittest
from src.ml.neural_network.model import BehaviorClassifier
from src.ml.rl.agent import QLearningAgent
import numpy as np

class TestML(unittest.TestCase):
    def test_model_initialization(self):
        classifier = BehaviorClassifier(input_dim=10)
        self.assertIsNotNone(classifier.model)

    def test_forward(self):
        classifier = BehaviorClassifier(input_dim=10)
        X = np.random.rand(5, 10)
        predictions = classifier.forward(X)
        self.assertEqual(predictions.shape, (5, 1))

    def test_rl_agent_initialization(self):
        agent = QLearningAgent(state_size=10, action_size=2)
        self.assertEqual(agent.q_table.shape, (10, 2))

    def test_rl_act(self):
        agent = QLearningAgent(state_size=10, action_size=2)
        state = 0
        action = agent.act(state)
        self.assertIn(action, [0, 1])

    def test_rl_learn(self):
        agent = QLearningAgent(state_size=10, action_size=2)
        state = 0
        action = 0
        reward = 1.0
        next_state = 1
        agent.learn(state, action, reward, next_state, done=False)
        self.assertNotEqual(agent.q_table[state, action], 0)

if __name__ == "__main__":
    unittest.main()


