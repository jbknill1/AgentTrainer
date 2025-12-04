import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F

class PNetCont(nn.Module):

    def __init__(self, n_observations, n_actions, max_action=1.0):
        super(PNetCont, self).__init__()
        self.layer1 = nn.Linear(n_observations, 128);
        self.layer2 = nn.Linear(128, 128);

        # every odd numbered return represents a mean while the even 
        # numbered returns represent a standard deviation
        self.layer3 = nn.Linear(128, sum(n_actions) * 2);
    
        self.max_action = max_action;

    # Called with either one element to determine next action, or a batch
    # during optimization. Returns tensor([[left0exp,right0exp]...]).
    def forward(self, x):
        

        x = F.relu(self.layer1(x))
        x = F.relu(self.layer2(x))
        x = F.relu(self.layer3(x))

        # resize to 2xn_actions as each action has a mean and stddev
        x =  x.view(x.numel()//2, 2) # [batch_size, n_actions, 2]
        x = self.max_action * F.sigmoid(x)  # or dim=-1 depending on your needs
        return x
