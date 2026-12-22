"""Person 4: pure and mixed Nash equilibria.

Convention (shared by the team):
    payoffs[player, ns_action, ew_action]
    player 0 = North-South (rows), player 1 = East-West (columns)
    actions, in order: GO, YIELD, STOP
"""
from itertools import combinations

import numpy as np
TOL = 1e-9


def pure_nash(payoffs):
    """Return every pure equilibrium as a list of (ns_action_index, ew_action_index)."""
    ns, ew = np.asarray(payoffs, dtype=float)
    ns_best = ns >= ns.max(axis=0, keepdims=True) - TOL   # best row in each column
    ew_best = ew >= ew.max(axis=1, keepdims=True) - TOL   # best column in each row
    return [(int(i), int(j)) for i, j in np.argwhere(ns_best & ew_best)]


def _indifference(matrix):
    """Find probabilities q over the columns that give every row the same value.

    Solves  matrix @ q - v = 0  and  sum(q) = 1.  Returns (q, v) or None.
    """
    k = len(matrix)
    system = np.block([[matrix, -np.ones((k, 1))],
                       [np.ones((1, k)), np.zeros((1, 1))]])
    target = np.zeros(k + 1)
    target[-1] = 1.0
    try:
        solution = np.linalg.solve(system, target)
    except np.linalg.LinAlgError:
        return None
    return solution[:k], solution[k]


def mixed_nash(payoffs):
    """Return the mixed equilibria as a list of (ns_probs, ew_probs) arrays.

    Method: support enumeration. Pure equilibria are left to pure_nash().
    Only equal-sized supports are tried, which finds all equilibria of a
    non-degenerate game. With tied payoffs there can be infinitely many
    equilibria, and this does not list them all.
    """
    ns, ew = np.asarray(payoffs, dtype=float)
    rows, cols = ns.shape
    found = []
    for k in range(2, min(rows, cols) + 1):
        for s_ns in combinations(range(rows), k):
            for s_ew in combinations(range(cols), k):
                # EW's mix q makes NS indifferent; NS's mix p makes EW indifferent.
                a = _indifference(ns[np.ix_(s_ns, s_ew)])
                b = _indifference(ew[np.ix_(s_ns, s_ew)].T)
                if a is None or b is None:
                    continue
                (q_s, v_ns), (p_s, v_ew) = a, b
                if q_s.min() <= TOL or p_s.min() <= TOL:
                    continue
                p, q = np.zeros(rows), np.zeros(cols)
                p[list(s_ns)], q[list(s_ew)] = p_s, q_s
                # No action outside the support may pay more.
                if (ns @ q).max() > v_ns + TOL or (p @ ew).max() > v_ew + TOL:
                    continue
                found.append((p, q))
    return found
