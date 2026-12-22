# Equilibrium Formulations
A strategy profile is a Nash equilibrium when neither agent can raise its own payoff by
changing its action alone.

Pure: (a_NS*, a_EW*) with u_NS(a_NS*, a_EW*) >= u_NS(a, a_EW*) for every action a, and the
same for EW. The solver marks each agent's best replies and keeps the cells marked by both.

Mixed: each agent picks probabilities over actions. Every action used with positive
probability must give the same expected payoff, and no unused action may give more. The
solver tries each pair of equal-sized supports, solves these linear equations, and keeps the
solutions that satisfy both conditions (support enumeration).

# Calculations (queues 3 and 3, no signal)
STOP is strictly dominated by YIELD, which leaves (NS, EW) payoffs:

|       | GO           | YIELD        |
|-------|--------------|--------------|
| GO    | -100, -100   | -2, -8.2     |
| YIELD | -8.2, -2     | -5.9, -5.9   |

Pure equilibria: (GO, YIELD) and (YIELD, GO).

Mixed: let q be the probability that EW plays GO. NS is indifferent when
-100q - 2(1-q) = -8.2q - 5.9(1-q), so q = 3.9 / 95.7 = 0.041. By symmetry NS also plays GO
with probability 0.041.

# Nash's Existence Theorem
Every game with finitely many players and finitely many actions has at least one Nash
equilibrium, possibly in mixed strategies (Nash, 1950). The proof applies a fixed-point
theorem to the best-response correspondence: the set of mixed profiles is compact and convex,
so some profile is a best response to itself. This game has 2 players and 3 actions each, so
the theorem applies. It guarantees existence, not uniqueness.

# Scenario Results

| Queues (NS, EW) | Signal | Emergency | Pure equilibria       | Mixed P(GO): NS, EW |
|-----------------|--------|-----------|-----------------------|---------------------|
| 3, 3            | none   | none      | (GO,YIELD), (YIELD,GO) | 0.041, 0.041       |
| 8, 1            | none   | none      | (GO,YIELD), (YIELD,GO) | 0.034, 0.057       |
| 3, 3            | none   | NS        | (GO,YIELD), (YIELD,GO) | 0.041, 0.208       |
| 3, 3            | NS     | none      | (GO,YIELD)             | none               |
| 3, 3            | EW     | none      | (YIELD,GO)             | none               |
| 3, 3            | EW     | NS        | (YIELD,GO)             | none               |

# Discussion
- Without a signal there are two pure equilibria, so the agents have a coordination problem.
  A signal leaves a single equilibrium.
- In a mixed equilibrium an agent's probabilities are set by the other agent's payoffs. An
  emergency vehicle on NS therefore raises EW's probability of GO, not NS's. The mixed
  equilibrium is not a good rule for giving priority.
- Limitation: an emergency vehicle facing a red light still yields at ordinary queue
  lengths, because the red-light fine (50) outweighs its delay cost.
