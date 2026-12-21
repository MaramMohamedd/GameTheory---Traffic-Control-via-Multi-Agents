"""Strict dominance and IESDS (Person 1). Works for any number of players.

Only domination by PURE strategies is checked.
"""
import numpy as np


def find_strictly_dominated(payoffs):
    """Return (player, dominated_index, dominating_index) or None."""
    for player in range(payoffs.shape[0]):
        # Rows = this player's actions, columns = all opponent profiles.
        own = np.moveaxis(payoffs[player], player, 0)
        own = own.reshape(own.shape[0], -1)
        for weak in range(own.shape[0]):
            for strong in range(own.shape[0]):
                if weak != strong and np.all(own[strong] > own[weak]):
                    return player, weak, strong
    return None


def iesds(payoffs, action_names):
    """Iterated Elimination of Strictly Dominated Strategies.

    action_names: one sequence of action names per player.
    Returns (reduced_payoffs, remaining_names, log).
    """
    names = [list(n) for n in action_names]
    reduced = payoffs.copy()
    log = []
    while (found := find_strictly_dominated(reduced)) is not None:
        player, weak, strong = found
        log.append((player, names[player][weak], names[player][strong]))
        reduced = np.delete(reduced, weak, axis=player + 1)
        del names[player][weak]
    return reduced, names, log
