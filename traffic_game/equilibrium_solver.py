"""Nash equilibrium solvers for the two-agent intersection game .

payoffs[player, ns_action, ew_action], player 0 = NS, player 1 = EW.
"""
from itertools import combinations

import numpy as np

ACTIONS = ("GO", "YIELD", "STOP")


def pure_nash(payoffs):
    """Return all pure equilibria as (ns_index, ew_index) pairs (see ACTIONS)."""
    ns, ew = np.asarray(payoffs, dtype=float)
    # A cell is an equilibrium if each action is a best response to the other.
    ns_best = (ns == ns.max(axis=0, keepdims=True))
    ew_best = (ew == ew.max(axis=1, keepdims=True))
    return [(int(i), int(j)) for i, j in np.argwhere(ns_best & ew_best)]


def _solve_indifference(matrix, own, other):
    """Find the opponent's mix over `other` that makes every action in `own` equal.

    matrix[own_action, opponent_action] is the deciding player's payoff.
    Returns the full probability vector, or None if no valid mix exists.
    """
    k = len(own)
    # Unknowns: k probabilities and the common expected payoff v.
    system = np.zeros((k + 1, k + 1))
    system[:k, :k] = matrix[np.ix_(own, other)]
    system[:k, k] = -1
    system[k, :k] = 1
    target = np.zeros(k + 1)
    target[k] = 1

    try:
        solution = np.linalg.solve(system, target)
    except np.linalg.LinAlgError:
        return None

    probs, value = solution[:k], solution[k]
    # Every supported action needs a positive probability.
    if np.any(probs <= 0):
        return None

    mix = np.zeros(matrix.shape[1])
    mix[list(other)] = probs
    # No unused action may pay more than the ones being mixed.
    unused = [a for a in range(matrix.shape[0]) if a not in own]
    if np.any(matrix[unused] @ mix > value):
        return None
    return mix


def mixed_nash(payoffs):
    """Return mixed equilibria as (ns_probs, ew_probs), by support enumeration.

    Probabilities follow the order GO, YIELD, STOP. Pure equilibria are not
    repeated here. Assumes a non-degenerate game (equal-size supports).
    """
    ns, ew = np.asarray(payoffs, dtype=float)
    results = []
    for size in range(2, len(ACTIONS) + 1):
        for ns_support in combinations(range(len(ACTIONS)), size):
            for ew_support in combinations(range(len(ACTIONS)), size):
                # EW's mix keeps NS indifferent, and NS's mix keeps EW indifferent.
                ew_mix = _solve_indifference(ns, ns_support, ew_support)
                ns_mix = _solve_indifference(ew.T, ew_support, ns_support)
                if ew_mix is not None and ns_mix is not None:
                    results.append((ns_mix, ew_mix))
    return results
