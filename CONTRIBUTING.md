# Contributing to AgentTrainer

First off, thanks for your interest in contributing to AgentTrainer! This document provides guidelines and instructions for contributing.

## Getting Started

### Prerequisites
- Python >= 3.11
- Git
- Familiarity with reinforcement learning concepts

### Development Setup

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/yourusername/AgentTrainer.git
   cd AgentTrainer
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install development dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Create a new branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

### Code Style

We use the following tools to maintain code quality:

- **Black** for code formatting
  ```bash
  black AgentTrainer/
  ```

- **Flake8** for linting
  ```bash
  flake8 AgentTrainer/
  ```

- **Pylint** for additional linting
  ```bash
  pylint AgentTrainer/
  ```

- **MyPy** for type checking
  ```bash
  mypy AgentTrainer/ --ignore-missing-imports
  ```

### Running Tests

```bash
# Run all tests
pytest AgentTrainer/Tests/ -v

# Run specific test file
pytest AgentTrainer/Tests/tQLearner.py -v

# Run with coverage
pytest AgentTrainer/Tests/ --cov=AgentTrainer --cov-report=html
```

### Before Committing

```bash
# Format code
black AgentTrainer/

# Run all linters and tests
flake8 AgentTrainer/
pylint AgentTrainer/ --exit-zero
mypy AgentTrainer/ --ignore-missing-imports
pytest AgentTrainer/Tests/ -v
```

## Making Changes

### Adding a New Agent

1. Create a new file in `AgentTrainer/Agents/YourAlgorithm/`
2. Implement the agent class inheriting from `RLAgentDisc` or `RLAgentCont`
3. Create an info class in the same directory (e.g., `YourAgentInfo.py`)
4. Add unit tests in `AgentTrainer/Tests/`
5. Update the README with usage examples

### Adding a New Model

1. Create a new file in `AgentTrainer/Models/ReinforcementModels/`
2. Implement your neural network model
3. Add unit tests
4. Document the model architecture

### Writing Tests

- Test files should be in `AgentTrainer/Tests/`
- Test files should start with `t` (e.g., `tMyAgent.py`)
- Use descriptive test names
- Aim for > 80% code coverage

Example test:
```python
import pytest
from AgentTrainer.Agents.QLearning.QLearner import QLearner
from AgentTrainer.Agents.QLearning.QLearnerInfo import QLearnerInfo
import gymnasium as gym

def test_qlearner_initialization():
    env = gym.make("CartPole-v1")
    info = QLearnerInfo(learning_rate=0.1)
    agent = QLearner(env, info)
    assert agent is not None
```

## Submitting Changes

1. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create a Pull Request**
   - Use a clear, descriptive title
   - Reference any related issues (#123)
   - Describe what changes you made and why
   - Include screenshots/examples if applicable

3. **PR Requirements**
   - All tests must pass
   - Code must be formatted with Black
   - No new linting errors
   - Documentation should be updated
   - Commit messages should be clear and descriptive

## Pull Request Process

1. Your PR will be reviewed by maintainers
2. Address any requested changes
3. Once approved, your PR will be merged
4. Your contribution will be acknowledged!

## Reporting Bugs

When reporting bugs, please include:
- Python version and OS
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error message/traceback
- Minimal code example

## Feature Requests

Feature requests are welcome! Please include:
- Use case and motivation
- Proposed implementation approach (if you have one)
- Any relevant RL algorithm papers or references

## Questions?

Feel free to open an issue to ask questions or discuss ideas before starting work!

## Code of Conduct

Be respectful and inclusive. We welcome contributors of all backgrounds and experience levels.

---

Thank you for contributing to AgentTrainer! 🎉
