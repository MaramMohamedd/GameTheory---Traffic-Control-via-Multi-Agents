"""Payoff matrix generator for the intersection game (Person 1).

Two agents: player 0 = North-South approach, player 1 = East-West approach.
Payoffs have shape (2, 3, 3): payoffs[player, ns_action, ew_action].
"""
import numpy as np

ACTIONS = ("GO", "YIELD", "STOP")
AGENTS = ("NS", "EW")

# Model assumptions. Tune these, and state them in the report.
DELAY = {  # (my action, other's action) -> my delay
    ("GO", "GO"): 0, ("GO", "YIELD"): 0, ("GO", "STOP"): 0,
    ("YIELD", "GO"): 4, ("YIELD", "YIELD"): 3, ("YIELD", "STOP"): 1,
    ("STOP", "GO"): 6, ("STOP", "YIELD"): 5, ("STOP", "STOP"): 8,
}
RISK = {  # expected safety cost, the same for both agents
    ("GO", "GO"): 100, ("GO", "YIELD"): 2, ("YIELD", "GO"): 2,
    ("YIELD", "YIELD"): 1,
}
FUEL = {"GO": 0, "YIELD": 1, "STOP": 2}
RED_LIGHT_FINE = 50


def delay_weight(queue, emergency=False):
    """Longer queues (or an ambulance) make each unit of delay cost more."""
    return 1 + 0.1 * queue + (5 if emergency else 0)


def build_payoffs(queues=(0, 0), green=None, emergency=(False, False)):
    """green is None (no signal), "NS" or "EW"."""
    if green not in (None, *AGENTS):
        raise ValueError("green must be None, 'NS' or 'EW'")
    payoffs = np.zeros((2, len(ACTIONS), len(ACTIONS)))
    for i, a in enumerate(ACTIONS):
        for j, b in enumerate(ACTIONS):
            for p, (mine, other) in enumerate(((a, b), (b, a))):
                cost = (DELAY[mine, other] * delay_weight(queues[p], emergency[p])
                        + FUEL[mine] + RISK.get((mine, other), 0))
                if mine == "GO" and green is not None and green != AGENTS[p]:
                    cost += RED_LIGHT_FINE
                payoffs[p, i, j] = -cost
    return payoffs
