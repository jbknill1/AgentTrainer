class QLearnerInfo:
    def __init__(obj, batch_size = 128,
                 render_cutoff = 100,
                 gamma = .99,
                 eps_start = .9,
                 eps_end = 0.05,
                 eps_decay = 1000,
                 tau = 0.005,
                 lr = 1e-4):
        obj.BATCH_SIZE = batch_size
        obj.RENDERING_CUTOFF = render_cutoff
        obj.GAMMA = gamma
        obj.EPS_START = eps_start
        obj.EPS_END = eps_end
        obj.EPS_DECAY = eps_decay
        obj.TAU = tau
        obj.LR = lr
