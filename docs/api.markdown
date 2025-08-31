# API Documentation

   ## Neural Network (`src/ml/neural_network/`)
   - `BehaviorClassifier(input_dim, hidden_dim=64)`: Initialize neural network for anomaly detection.
     - `input_dim`: Number of input features (e.g., 10 for dataset metrics).
     - `hidden_dim`: Size of hidden layer.
   - `forward(X)`: Run forward propagation on input `X` (numpy array).
   - `train(X_train, y_train, epochs=10, batch_size=32)`: Train using backpropagation.
   - `save_model(path)`: Save model to `path`.
   - `generate_dataset(num_samples=1000, num_features=10, output_path)`: Generate dataset with `num_samples` rows.

   ## Reinforcement Learning (`src/ml/rl/`)
   - `QLearningAgent(state_size, action_size)`: Initialize Q-learning agent.
     - `state_size`: Number of discrete states (e.g., 10).
     - `action_size`: Number of actions (e.g., 2 for allow/block).
   - `act(state)`: Select action for `state` using epsilon-greedy policy.
   - `learn(state, action, reward, next_state, done)`: Update Q-table.
   - `save_q_table(path)`: Save Q-table to `path`.
   - `load_q_table(path)`: Load Q-table from `path`.

   - `NetworkEnvironment()`: Initialize simulated network environment.
   - `reset()`: Reset environment to initial state.
   - `step(action)`: Simulate one step, returning next state, reward, and done flag.

   ## Sandbox Detection (`src/analysis/sandbox_detect.c`)
   - `int is_sandbox()`: Check if running in a sandbox (returns 1 if sandbox, 0 otherwise).

   ## Network Communication (`src/network/`)
   - `SafeServer()`: Initialize TLS server (if implemented).
     - `start()`: Start listening for connections.
     - `handle_client(conn)`: Handle client data.