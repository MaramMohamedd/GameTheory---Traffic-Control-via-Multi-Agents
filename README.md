# Game-Theoretic Traffic Control

Two agents (North-South and East-West approaches) share an intersection.

## Run
    pip install -r requirements.txt pytest
    python main.py
    python -m pytest

## Layout
| File | Owner |
|---|---|
| traffic_game/environment.py, payoffs.py, dominance.py | Person 1 |
| traffic_game/extensive_form.py | Person 2 |
| traffic_game/beliefs_best_response.py | Person 3 |
| traffic_game/equilibrium_solver.py | Person 4 |
| traffic_game/simulation_analytics.py | Person 5 |

## Shared rules
- Actions, in this order: GO, YIELD, STOP. Player 0 = NS, player 1 = EW.
- Payoffs are a NumPy array: payoffs[player, ns_action, ew_action].
- Each person works on a branch (person2-extensive, ...) and opens a pull request.
