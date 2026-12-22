# Nash Equilibrium Analysis of the Intersection Game

## 1. Objective
This part of the project finds the stable outcomes of the game between the North-South (NS) and East-West (EW) agents. Each agent chooses GO, YIELD or STOP. A Nash equilibrium is a pair of strategies from which neither agent gains by changing on its own.

## 2. Method

### Equilibrium Formulations
A strategy profile is a Nash equilibrium when neither agent can raise its own payoff by changing its action alone.

Pure: (a\_NS\*, a\_EW\*) with u\_NS(a\_NS\*, a\_EW\*) >= u\_NS(a, a\_EW\*) for every action a, and the same for EW. The solver marks each agent's best replies and keeps the cells marked by both.

Mixed: each agent picks probabilities over actions. Every action used with positive probability must give the same expected payoff, and no unused action may give more. The solver tries each pair of equal-sized supports, solves these linear equations, and keeps the solutions that satisfy both conditions (support enumeration).

### 2.1 Pure equilibria
`pure_nash()` marks NS's best action against each EW action, and EW's best action against each NS action. A cell marked by both is a pure equilibrium.

### 2.2 Mixed equilibria
In a mixed equilibrium, agents choose actions with probabilities. `mixed_nash()` uses support enumeration, where the support is the set of actions played with positive probability:

1. Choose a support of equal size (2 or 3 actions) for each agent.
2. Solve the linear equations that give the opponent the same expected payoff for every action in its support, with probabilities summing to 1.
3. Keep the solution only if all probabilities are positive and no action outside the support pays more.

## 3. Worked Example: Queues of 3, No Signal
STOP always pays less than YIELD, so it is strictly dominated and removed. The remaining payoffs (NS, EW) are:

| NS \ EW | GO | YIELD |
|---|---|---|
| **GO** | -100, -100 | -2, -8.2 |
| **YIELD** | -8.2, -2 | -5.9, -5.9 |

**Pure equilibria.** (GO, YIELD) and (YIELD, GO). In each, changing alone makes that agent worse off.

**Mixed equilibrium.** Let q be the probability that EW plays GO. NS is indifferent between GO and YIELD when:

- Payoff of GO: -100q - 2(1 - q) = -2 - 98q
- Payoff of YIELD: -8.2q - 5.9(1 - q) = -5.9 - 2.3q
- Setting them equal: q = 3.9 / 95.7 = 0.041

The game is symmetric, so NS also plays GO with probability 0.041. Each agent expects a payoff of about -5.99, and both choose GO together about 0.17% of the time.

![Payoff matrix with the pure Nash equilibria highlighted](../results/Payoff%20heatmap.png)

*Figure 1: Full payoff matrix (NS, EW) for queues of 3 and no signal. The highlighted cells are the pure Nash equilibria.*

## 4. Existence of Equilibrium
Nash's theorem (1950) states that every game with a finite number of players and actions has at least one equilibrium in mixed strategies (pure strategies are a special case). Our game has two players with three actions each, so an equilibrium must exist. The theorem does not say that it is unique or pure.

## 5. Results

| Queues (NS, EW) | Signal | Emergency | Pure equilibria | Mixed P(GO): NS, EW |
|---|---|---|---|---|
| 3, 3 | None | None | (GO, YIELD), (YIELD, GO) | 0.041, 0.041 |
| 8, 1 | None | None | (GO, YIELD), (YIELD, GO) | 0.034, 0.057 |
| 3, 3 | None | NS | (GO, YIELD), (YIELD, GO) | 0.041, 0.208 |
| 3, 3 | NS green | None | (GO, YIELD) | None |
| 3, 3 | EW green | None | (YIELD, GO) | None |
| 3, 3 | EW green | NS | (YIELD, GO) | None |

![Mixed-equilibrium probability of GO against NS queue length](../results/queue_vs_go.png)

*Figure 2: Mixed-equilibrium probability of GO as the NS queue grows, with the EW queue fixed at 3.*

As the NS queue grows from 0 to 20, EW's probability of GO rises from about 3.1% to 9.5%, while NS's stays at about 4.1%. NS's mix is chosen to keep EW indifferent, and EW's payoffs do not change.

