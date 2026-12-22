# Experimental Setup
Each controller runs for 200 steps on four arrival-rate scenarios (mean vehicles per step for
NS and EW). Results are averaged over 30 seeds, and every controller sees the same arrivals
for a given seed. Both queues start at 3 vehicles.

- Random (baseline): each action is equally likely.
- Fixed signal (baseline): GO on green and STOP on red, switching every 5 steps.
- Mixed Nash: no signal, each agent samples its mixed equilibrium strategy.
- Coordinated Nash: no signal, both agents follow a shared rule that picks the pure
  equilibrium in which the longer queue goes.
- Sequential: the longer queue moves first and the other replies (backward induction).
- Learning: each agent counts the other's past actions and plays a best response to them
  (fictitious play, Person 3). Each starts with small random counts, because identical starting
  beliefs make both agents always choose the same action.

Waiting time is total queued vehicle-steps divided by arrivals (Little's law). Convergence is
the first step of 20 consecutive steps in a pure equilibrium.

# Results
Average waiting time in steps (collisions per 200 steps in brackets).

| Controller       | Light 0.5, 0.5 | Medium 1.0, 1.0 | Heavy 1.4, 1.4 | Unequal 2.0, 0.5 |
|------------------|----------------|-----------------|----------------|------------------|
| Random           | 3.57 (23.1)    | 13.58 (23.1)    | 32.74 (23.1)   | 44.14 (23.1)     |
| Fixed signal     | 2.70 (0)       | 3.20 (0)        | 5.62 (0)       | 23.18 (0)        |
| Mixed Nash       | 1.66 (0.4)     | 8.19 (0.6)      | 25.54 (4.5)    | 52.27 (3.1)      |
| Coordinated Nash | 1.26 (0)       | 1.55 (0)        | 3.25 (0)       | 2.01 (0)         |
| Sequential       | 1.26 (0)       | 1.55 (0)        | 3.25 (0)       | 2.01 (0)         |
| Learning         | 49.11 (0.1)    | 49.98 (0.0)     | 50.14 (28.6)   | 30.75 (1.3)      |

Average total queue length in vehicles (NS + EW).

| Controller       | Light 0.5, 0.5 | Medium 1.0, 1.0 | Heavy 1.4, 1.4 | Unequal 2.0, 0.5 |
|------------------|----------------|-----------------|----------------|------------------|
| Random           | 3.67           | 27.67           | 92.01          | 111.07           |
| Fixed signal     | 2.76           | 6.44            | 15.86          | 58.40            |
| Mixed Nash       | 1.72           | 16.80           | 71.81          | 131.27           |
| Coordinated Nash | 1.29           | 3.13            | 9.21           | 5.07             |
| Sequential       | 1.29           | 3.13            | 9.21           | 5.07             |
| Learning         | 50.24          | 100.27          | 140.23         | 77.40            |

Convergence (20 consecutive steps in a pure equilibrium):

| Controller                     | Runs that converged | Average starting step |
|--------------------------------|---------------------|-----------------------|
| Coordinated Nash, Sequential   | 100%                | 0                     |
| Learning                       | 100%                | 7 to 9                |
| Mixed Nash (unequal only)      | 90%                 | 152                   |
| Random, Fixed signal           | 0%                  | -                     |

Plots: results/queue_length.png, results/waiting.png, results/collisions.png.

# Analysis
- Coordinated Nash has the lowest waiting time and queue length in all four scenarios
  (tied with Sequential).
- Sequential gives the same results as Coordinated Nash: the longer queue moves first, goes,
  and the other yields. The same assumptions about shared information apply to it.
- Mixed Nash beats the fixed signal only in light traffic. Its agents usually both YIELD,
  which clears about one vehicle each per step, so queues grow as traffic increases.
- The fixed signal cannot react to queues. With unequal traffic, NS gets green half the time
  (about 1.5 vehicles per step) but receives 2.0, so its queue grows.
- Coordinated Nash is in equilibrium from step 0 by construction. This is not learning speed.
- Learning converges quickly but performs badly. The agents settle on one equilibrium and keep
  it, so one direction always goes and the other always yields. The yielding queue never
  clears. Fast convergence to an equilibrium does not mean fair or efficient traffic.

# Limitations
- The coordinated rule assumes both agents see both queues and share a tie-break. This is an
  advantage that the fixed signal and Mixed Nash do not have.
- Learning results depend on the starting counts. Ten times larger starting counts slow
  convergence (about 40 to 65 steps, in 80% to 97% of runs) and reduce waiting time to
  between 18 and 40 steps, which is still worse than Coordinated Nash.
- Waiting time for a queue that is never served depends on the length of the simulation.
- When queues pass about 230 vehicles, the delay cost outweighs the collision cost and the
  game's only equilibrium becomes (GO, GO). This is a flaw in the payoff constants.

# Conclusion
In this model, equilibrium play helps most when the agents can coordinate on which pure
equilibrium to play, and can change it as queues change. Independent mixed play avoids most
collisions but wastes capacity, and repeated best response locks into one direction.
