"""Person 2: sequential yielding game and backward induction.

Input: payoffs of shape (2, 3, 3) from build_payoffs().
"""


import numpy as np


def backward_induction(payoffs, first_mover=0):

    if first_mover not in (0, 1):
        raise ValueError("first_mover must be 0 (NS) or 1 (EW)")
    second = 1 - first_mover

    best_value, best_outcome = -np.inf, None
    for first_action in range(payoffs.shape[1 + first_mover]):
        # Step 1: the second mover sees first_action and picks its best reply.
        outcome = [0, 0]
        outcome[first_mover] = first_action
        replies = []
        for reply in range(payoffs.shape[1 + second]):
            outcome[second] = reply
            replies.append(payoffs[(second, *outcome)])
        outcome[second] = int(np.argmax(replies))

        # Step 2: the first mover keeps the action with the best result for itself.
        value = payoffs[(first_mover, *outcome)]
        if value > best_value:
            best_value, best_outcome = value, tuple(outcome)
    return best_outcome
