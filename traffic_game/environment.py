"""Multi-agent intersection environment (Person 1)."""
import numpy as np

from .payoffs import ACTIONS, AGENTS, build_payoffs


class TrafficEnvironment:
    def __init__(self, arrival_rates=(1.0, 1.0), signal_period=None, seed=0):
        """signal_period=None means an uncontrolled intersection."""
        self.arrival_rates = arrival_rates
        self.signal_period = signal_period
        self.seed = seed
        self.reset()

    def reset(self):
        self.rng = np.random.default_rng(self.seed)
        self.queues = [3, 3]
        self.t = 0
        return self.state()

    @property
    def green(self):
        if self.signal_period is None:
            return None
        return AGENTS[(self.t // self.signal_period) % 2]

    def state(self):
        return {"t": self.t, "queues": tuple(self.queues), "green": self.green}

    def payoff_matrix(self):
        """The game the agents face right now."""
        return build_payoffs(self.queues, self.green)

    def step(self, actions):
        """actions: (ns_action, ew_action) as strings from ACTIONS.

        Returns (next_state, (ns_payoff, ew_payoff), info).
        """
        actions = tuple(actions)
        i, j = (ACTIONS.index(a) for a in actions)
        rewards = tuple(float(x) for x in self.payoff_matrix()[:, i, j])
        collision = actions == ("GO", "GO")
        passed = [0, 0]
        for p in (0, 1):
            mine, other = actions[p], actions[1 - p]
            capacity = 0
            if mine == "GO" and not collision:
                capacity = 3
            elif mine == "YIELD" and other != "GO":
                capacity = 2 if other == "STOP" else 1
            passed[p] = min(capacity, self.queues[p])
            self.queues[p] += int(self.rng.poisson(self.arrival_rates[p])) - passed[p]
        self.t += 1
        return self.state(), rewards, {"collision": collision, "passed": tuple(passed)}
