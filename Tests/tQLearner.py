'''

want to be able to say:

Qlearner = QLearner(env, q_learner_info);

Qlearner.learn();

Qlearner.execute();



'''
#from ..Agents.QLearning.QLearner import QLearner
from AgentTrainer.Agents.QLearning.QLearner import QLearner
from AgentTrainer.Agents.QLearning.QLearnerInfo import QLearnerInfo
#import Agents.QLearning.QLearnerInfo
#from Agents.QLearning import QLearner, QLearnerInfo

import gymnasium as gym

env = gym.make("Acrobot-v1", render_mode="rgb_array")
import matplotlib.pyplot as plt


# set up matplotlib

# Use default values
QL_Info = QLearnerInfo(render_cutoff=-60);
QL = QLearner(env, QL_Info);

QL.train(num_episodes = 300);