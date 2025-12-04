from RLAgent import RLAgent
'''
class QLearner(RLAgent):
    def __init__(self, env, agent_info):
        RLAgent.__init__(self, env, agent_info);


    def get_action(self, state):
        return self.policy_net(state).max(1).indices.view(1, 1)

    def get_action_training(self, state):
        sample = random.random()
        eps_threshold = EPS_END + (EPS_START - EPS_END) * \
            math.exp(-1. * steps_done / EPS_DECAY)
        steps_done += 1
        if sample > eps_threshold:
            with torch.no_grad():
                # t.max(1) will return the largest column value of each row.
                # second column on max result is index of where max element was
                # found, so we pick action with the larger expected reward.
                return policy_net(state).max(1).indices.view(1, 1)
        else:
            return torch.tensor([[env.action_space.sample()]], device=device, dtype=torch.long)


    def step(self, action):
        next_state, reward, done, truncated, info = self.env.step(action.item())
        if done or truncated:
            next_state = None
        return next_state, reward, done, truncated, info

        '''