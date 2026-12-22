# Role 3: Beliefs and Best Response

## The idea
An agent cannot know what the other direction will do, so it:
1. counts what the opponent did before,
2. turns the counts into probabilities (its **belief**),
3. picks the action with the highest **expected payoff** (its **best response**),
4. repeats next round with the new information (**learning**).

This learning method is known as *fictitious play*.

## Formulas
Belief: theta_j(s) = n(s) / (total observations). With no observations, each action gets 1/3.

Expected payoff: u_i(s_i, theta_j) = sum over s_j of theta_j(s_j) * u_i(s_i, s_j)

Best response: BR_i(theta_j) = the s_i that maximizes u_i(s_i, theta_j).
In the code, ties go to the first action in the order GO, YIELD, STOP.

## Worked example (sample payoffs, not the project's)
NS payoffs (rows: NS action, columns: EW action)

| NS \ EW | GO | YIELD | STOP |
|---|---|---|---|
| GO | -10 | 3 | 3 |
| YIELD | 1 | -1 | 1 |
| STOP | -2 | -2 | -2 |

NS saw EW play GO 2 times, YIELD once, STOP once, so belief = (0.5, 0.25, 0.25).

- GO: 0.5(-10) + 0.25(3) + 0.25(3) = -3.5
- YIELD: 0.5(1) + 0.25(-1) + 0.25(1) = 0.5
- STOP: -2

Best response: **YIELD**.

## Functions
| Function | What it does |
|---|---|
| `update_belief(counts, observed_action)` | adds one observation; returns (counts, probabilities) |
| `belief_from_counts(counts)` | counts to probabilities |
| `expected_payoffs(payoffs, player, belief)` | expected payoff of each action |
| `best_response(payoffs, player, belief)` | index of the best action |
| `repeated_play(payoffs, rounds, initial_counts)` | both agents learn over time; returns history and final beliefs |

## Limitation (mention this in the report)
If both agents have identical payoffs and start with identical beliefs, they always
choose the same action (both YIELD, then both GO, and so on). They never reach
(GO, YIELD). With the sample payoffs, starting from different past observations lets
them settle on (GO, YIELD). Repeated best response does not guarantee coordination.

## How to test
    python -m pytest tests/test_beliefs_best_response.py
