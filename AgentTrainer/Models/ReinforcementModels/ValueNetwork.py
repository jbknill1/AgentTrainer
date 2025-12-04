import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F

class Value(nn.Module):

    def __init__(self, n_observations):
        super(Value, self).__init__()
        self.layer1 = nn.Linear(n_observations, 128)
        self.layer2 = nn.Linear(128, 128)
        self.layer3 = nn.Linear(128, 1)

    # This is used to determine the value of a state. Used in Actor Critic methods
    def forward(self, x):
        x = F.relu(self.layer1(x))
        x = F.relu(self.layer2(x))
        return self.layer3(x)
