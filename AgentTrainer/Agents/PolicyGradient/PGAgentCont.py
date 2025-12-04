from AgentTrainer.Agents.RLAgentDisc import RLAgent, Transition
from AgentTrainer.Models.ReinforcementModels.PolicyNetworkCont import PNetCont
import torch
from torch.cuda import is_available as cuda_available
import torch
from itertools import count
import matplotlib.pyplot as plt



class PGAgentCont(RLAgent):
    def __init__(self, env, agent_info):
        RLAgent.__init__(self, env, agent_info);

        self.device = torch.device(
            "cuda" if cuda_available() else
            "cpu"
            )

        # Instantiate DQN for policy and target networks
        self.policy_net = PNetCont(self.n_observations, self.n_actions).to(self.device);

        self.optimizer = torch.optim.Adam(self.policy_net.parameters(), lr=self.agent_info.LR);
        self.steps_done = 0;

    def _get_action_discrete(self, state):
        return torch.sample(self.policy_net(state));

    def _get_action_continuous(self, state):
        return self.policy_net(state);

    def get_action(self, state):
        # For inference we turn off the gradients
        with torch.no_grad():
            return self.policy_net(state);

    def get_action_training(self, state):
        # For training we turn on the gradients
        return self.policy_net(state);


    def training_step(self, action_space):

        mu, sigma = action_space[:, 0], torch.exp(action_space[:, 1])
        dist = torch.distributions.Normal(mu, sigma);
        action_to_take = dist.sample();
        log_prob_action = dist.log_prob(action_to_take);

        next_state, reward, terminated, truncated, info = self.env.step(action_to_take)
                
        done = terminated or truncated

        if done:
            next_state = None

        return next_state, reward, log_prob_action, done
    
    def calculate_discounted_rewards(self, rewards):
        # taken from policy gradient theorem datacamp.com tutorial
        discounted_rewards = [0]*len(rewards);
        R = 0

        for idx, r in enumerate(reversed(rewards)):
            R = r + R*self.agent_info.GAMMA;
            discounted_rewards[-idx] = R;
    
        return discounted_rewards
    

    def get_log_probabilities(self, action):
        return
    
    def trainingLoop(self, batch_size):

        batch_discounted_rewards = torch.tensor([]);
        batch_log_probabilities = torch.tensor([]);

        for i in range(batch_size):
            # Initialize the environment and get its state
            state, info = self.env.reset()
            rewards = [];
            
            for t in count():
                state = torch.tensor(state, dtype=torch.float32, device=self.device).unsqueeze(0);
                state.requires_grad = True;
                # Select and perform an action
                action = self.get_action_training(state)

                next_state, reward, log_prob_action, done = self.training_step(action);

                rewards.append(reward);
                batch_log_probabilities = torch.cat((batch_log_probabilities, log_prob_action));
                
                # Move to the next state
                state = next_state

                if done:
                    self.training_rewards.append(sum(rewards));
                    self._plot_durations()
                    break
            
            # Calculate the discounted rewards
            discounted_rewards = self.calculate_discounted_rewards(rewards);
            batch_discounted_rewards = torch.cat((batch_discounted_rewards, torch.tensor(discounted_rewards, device=self.device)));
        
        # Calculate discounted rewards
        self.optimize_model(batch_discounted_rewards, batch_log_probabilities);
        
    
    def train(self, num_episodes=200):

        batch_size = self.agent_info.BATCH_SIZE;
        for i_episode in range(0, num_episodes, batch_size):
            self.trainingLoop(batch_size);
        

        
        print('Complete')
        self._plot_durations(show_result=True)
        plt.ioff()
        plt.show()

    def optimize_model(self, discounted_rewards, log_probabilities):
        
        
        # Compute loss by multiplying the discounted rewards with the log probabilities
        loss = -(discounted_rewards.detach() * log_probabilities).sum();
        
        loss.backward()
        self.optimizer.step()
        
        self.optimizer.zero_grad();
        return


    def _plot_durations(self, show_result=False):
        plt.figure(1)
        durations_t = torch.tensor(self.training_rewards, dtype=torch.float)
        if show_result:
            plt.title('Result')
        else:
            plt.clf()
            plt.title('Training...')
        plt.xlabel('Episode')
        plt.ylabel('Duration')
        plt.plot(durations_t.numpy())
        # Take 100 episode averages and plot them too
        if len(durations_t) >= 100:
            means = durations_t.unfold(0, 100, 1).mean(1).view(-1)
            means = torch.cat((torch.zeros(99), means))
            plt.plot(means.numpy())

        plt.pause(0.001)  # pause a bit so that plots are updated
        
    
