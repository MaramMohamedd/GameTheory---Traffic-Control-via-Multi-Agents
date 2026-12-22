"""Role 3: beliefs and best response for the two-agent traffic game.

Shared rules: actions are GO, YIELD, STOP (0, 1, 2), player 0 is NS,
player 1 is EW, and payoffs[player, ns_action, ew_action].
"""
import numpy as np

ACTIONS = ("GO", "YIELD", "STOP")
NS, EW = 0, 1


def belief_from_counts(counts):
    """Turn counts of the opponent's past actions into probabilities."""
    counts = np.asarray(counts, dtype=float)
    if counts.shape != (len(ACTIONS),) or np.any(counts < 0):
        raise ValueError("counts must be 3 non-negative numbers")
    if counts.sum() == 0:  # nothing seen yet: all actions equally likely
        return np.full(len(ACTIONS), 1 / len(ACTIONS))
    return counts / counts.sum()


def update_belief(counts, observed_action):
    """Add one observed action (0, 1 or 2). Return (new_counts, probabilities)."""
    counts = np.array(counts, dtype=float)  # copy
    counts[observed_action] += 1
    return counts, belief_from_counts(counts)


def expected_payoffs(payoffs, player, belief):
    """Expected payoff of each of the player's actions, given a belief."""
    if player == NS:
        return payoffs[NS] @ belief  # NS picks the row
    if player == EW:
        return belief @ payoffs[EW]  # EW picks the column
    raise ValueError("player must be 0 (NS) or 1 (EW)")


def best_response(payoffs, player, belief):
    """Index of the best action. Ties go to the first in GO, YIELD, STOP."""
    return int(np.argmax(expected_payoffs(payoffs, player, belief)))


def repeated_play(payoffs, rounds=50, initial_counts=None):
    """Both agents repeatedly best-respond to what they have seen so far.

    initial_counts[i] is what player i has already seen the OTHER player do.
    Returns the list of (ns_action, ew_action) and the final beliefs.
    """
    if initial_counts is None:
        counts = np.zeros((2, len(ACTIONS)))
    else:
        counts = np.array(initial_counts, dtype=float)  # copy

    history = []
    for _ in range(rounds):
        # Both choose before either sees this round's action.
        ns = best_response(payoffs, NS, belief_from_counts(counts[NS]))
        ew = best_response(payoffs, EW, belief_from_counts(counts[EW]))
        counts[NS], _ = update_belief(counts[NS], ew)
        counts[EW], _ = update_belief(counts[EW], ns)
        history.append((ns, ew))

    return history, [belief_from_counts(counts[NS]), belief_from_counts(counts[EW])]
