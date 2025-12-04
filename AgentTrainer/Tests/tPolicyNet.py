'''

want to be able to say:

Qlearner = QLearner(env, q_learner_info);

Qlearner.learn();

Qlearner.execute();



'''
#from ..Agents.QLearning.QLearner import QLearner
from AgentTrainer.Agents.PolicyGradient.PGAgent import PGAgent
from AgentTrainer.Agents.PolicyGradient.PGInfo import PGInfo
#import Agents.QLearning.QLearnerInfo
#from Agents.QLearning import QLearner, QLearnerInfo

import gymnasium as gym

env = gym.make("CartPole-v1", render_mode="rgb_array")
import matplotlib.pyplot as plt


# set up matplotlib

# Use default values
QL_Info = PGInfo(batch_size=1);
QL = PGAgent(env, QL_Info);

QL.train(num_episodes = 300);

