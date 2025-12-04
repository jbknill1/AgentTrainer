# AgentTrainer

A Python framework for training reinforcement learning agents using various algorithms including Q-Learning, Policy Gradient, and Actor-Critic methods.

## Features

- **Multiple RL Algorithms**: Q-Learning, Policy Gradient (discrete & continuous), Actor-Critic
- **Gymnasium Integration**: Compatible with OpenAI Gymnasium environments
- **Deep Learning**: Built on PyTorch for neural network models
- **Modular Design**: Easy to extend with new agents and environments

## Project Structure

```
AgentTrainer/
├── Agents/              # RL Agent implementations
│   ├── QLearning/      # Q-Learning agents
│   ├── PolicyGradient/ # Policy Gradient agents
│   └── ActorCritic/    # Actor-Critic agents
├── Models/              # Neural network models
│   ├── ReinforcementModels/
│   └── InferenceModels/
├── Trainers/            # Training routines
├── Tests/               # Unit tests
└── UI/                  # User interface
```

## Installation

### Local Development

```bash
# Clone the repository
git clone https://github.com/yourusername/AgentTrainer.git
cd AgentTrainer

# Install in development mode
pip install -e .
```

### Docker/Dev Container

This project includes a Dev Container configuration for VS Code:

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop)
2. Install [VS Code Remote Container Extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
3. Open the project in VS Code and select "Reopen in Container"

## Requirements

- Python >= 3.11
- numpy
- gymnasium
- torch
- matplotlib

Optional for physics simulations:
- box2d-py
- gymnasium[box2d]

## Usage

### Basic Q-Learning Example

```python
from AgentTrainer.Agents.QLearning.QLearner import QLearner
from AgentTrainer.Agents.QLearning.QLearnerInfo import QLearnerInfo
import gymnasium as gym

env = gym.make("CartPole-v1")
q_info = QLearnerInfo(learning_rate=0.1, discount_factor=0.99)
agent = QLearner(env, q_info)

agent.learn(num_episodes=500)
agent.execute(num_episodes=10)
```

### Policy Gradient Example

```python
from AgentTrainer.Agents.PolicyGradient.PGAgent import PGAgent
from AgentTrainer.Agents.PolicyGradient.PGInfo import PGInfo
import gymnasium as gym

env = gym.make("CartPole-v1")
pg_info = PGInfo(batch_size=32, learning_rate=0.01)
agent = PGAgent(env, pg_info)

agent.train(num_episodes=300)
```

## Testing

Run the test suite:

```bash
python -m pytest AgentTrainer/Tests/
```

Or run individual tests:

```bash
python -m pytest AgentTrainer/Tests/tQLearner.py -v
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Authors

- Josh B

## Acknowledgments

- OpenAI for Gymnasium
- PyTorch team for the deep learning framework
