'''

want to be able to say:

Qlearner = QLearner(env, q_learner_info);

Qlearner.learn();

Qlearner.execute();



'''
#from ..Agents.QLearning.QLearner import QLearner
from AgentTrainer.Agents.PolicyGradient.PGAgentCont import PGAgentCont
from AgentTrainer.Agents.PolicyGradient.PGInfo import PGInfo
#import Agents.QLearning.QLearnerInfo
#from Agents.QLearning import QLearner, QLearnerInfo

import gymnasium as gym

env = gym.make("MountainCarContinuous-v0", render_mode="rgb_array", max_episode_steps=500)
import matplotlib.pyplot as plt


# set up matplotlib

# Use default values
QL_Info = PGInfo(batch_size=1, lr = .01, gamma=.99);
QL = PGAgentCont(env, QL_Info);

QL.train(num_episodes = 1500);

