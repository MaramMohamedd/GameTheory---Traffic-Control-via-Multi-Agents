# Environment Architecture
The system models one intersection with two agents, the North-South (NS) and East-West (EW)
approaches. The state holds the time step, both queue lengths and the signal (none, NS green
or EW green). Vehicles arrive following a Poisson distribution. At each step both agents choose
simultaneously, receive payoffs, and the queues are updated. GO clears up to 3 vehicles unless
both choose GO (a collision, which clears none). YIELD clears up to 2 against STOP, 1 against
YIELD and none against GO. STOP clears none.

# Agent Action Spaces
Each agent chooses from {GO, YIELD, STOP}: cross at once, cross cautiously, or remain still.

# Payoff Matrix Formulations
u_i(a_i, a_j) = -[ D(a_i, a_j) * w_i + F(a_i) + R(a_i, a_j) + P_i ]

- D: delay. F: fuel cost (GO 0, YIELD 1, STOP 2). R: safety cost (100 for GO/GO).
- w_i = 1 + 0.1 * queue_i (+5 for an emergency vehicle).
- P_i = 50 if agent i plays GO on a red light, otherwise 0.

The constants are modelling assumptions, not measured traffic data.

# Dominance and IESDS
s strictly dominates s' for player i if u_i(s, a) > u_i(s', a) for every opponent action a.
The program removes one dominated strategy at a time until none remains.

- Without a signal, STOP is eliminated for both agents. The remaining GO/YIELD game has the
  structure of the game of Chicken, so dominance alone cannot solve it.
- With NS green, IESDS leaves the single profile (NS: GO, EW: YIELD).

Limitation: only domination by pure strategies is tested.
