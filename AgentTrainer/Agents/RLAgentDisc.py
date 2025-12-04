from collections import namedtuple
from abc import abstractmethod

Transition = namedtuple('Transition',
                        ('state', 'action', 'next_state', 'reward'));

class RLAgent:
    def __init__(self, env, agent_info):
        self.env = env;
        self.agent_info = agent_info;
        self.training_rewards = [];
        
        # Get number of actions from gym action space
        if self.env.action_space.__class__.__name__ == "Discrete":
            self.n_actions = self.env.action_space.n
        elif self.env.action_space.__class__.__name__ == "Box":
            self.n_actions = self.env.action_space.shape
        elif self.env.action_space.__class__.__name__ == "MultiDiscrete":
            Exception("MultiDiscrete action space not supported yet");
        elif self.env.action_space.__class__.__name__ == "MultiBinary":
            Exception("MultiBinary action space not supported yet");
        elif self.env.action_space.__class__.__name__ == "Text":
            Exception("Text action space not supported yet");
        else:
            Exception("Unknown action space type: " + self.env.action_space.__class__.__name__);

        # Get the number of state observations
        self.state, self.info = self.env.reset()
        self.n_observations = len(self.state)

    @abstractmethod
    def get_action(self, state):
        """Abstract method to get an action based on the current state."""
        pass
        
    @abstractmethod
    def get_action_training(self, state):
        """Abstract method to get an action based on the current state."""
        pass
    
    @abstractmethod
    def step(self, action):
        pass




