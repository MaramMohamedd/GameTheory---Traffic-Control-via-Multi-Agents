# Extensive Form and Backward Induction


## Objective

The normal form treats the two drivers as deciding at the same time. The extensive form models a sequential version: one agent moves, the other observes that move and then replies.

## Model

- **Players:** North-South (NS) and East-West (EW).
- **Actions:** GO, YIELD, STOP.
- **Order:** NS moves first by default. EW can also be set as the first mover.
- **Information:** perfect, because the second mover sees the first move.
- **Payoffs:** the negative of each agent’s cost (weighted delay, fuel, safety risk and any red-light fine), taken from `build_payoffs()`.

## Decision tree

Queues of 3, no signal, NS first. Payoffs are (NS, EW).

```
NS
├── GO
│   ├── EW: GO     (-100, -100)
│   ├── EW: YIELD  (-2, -8.2)     ← best reply
│   └── EW: STOP   (0, -9.8)
├── YIELD
│   ├── EW: GO     (-8.2, -2)     ← best reply
│   ├── EW: YIELD  (-5.9, -5.9)
│   └── EW: STOP   (-2.3, -8.5)
└── STOP
    ├── EW: GO     (-9.8, 0)      ← best reply
    ├── EW: YIELD  (-8.5, -2.3)
    └── EW: STOP   (-12.4, -12.4)
```

## Sequential strategies

A strategy states what a player does at every point where it may have to decide. NS has 3 strategies. EW has 3³ = 27, because it needs a reply to each of the 3 NS moves.

## Solution by backward induction

1. For each NS move, find EW’s best reply: YIELD after GO, GO after YIELD, and GO after STOP.
2. NS compares its payoffs given those replies: -2 for GO, -8.2 for YIELD and -9.8 for STOP.
3. NS chooses GO and EW replies YIELD.

The subgame perfect equilibrium is NS: GO, and EW: (YIELD after GO, GO after YIELD, GO after STOP). The resulting outcome is **(GO, YIELD)**.

## Analysis

| Scenario | Outcome (NS, EW) | Payoffs |
|---|---|---|
| No signal, NS first | (GO, YIELD) | (-2, -8.2) |
| No signal, EW first | (YIELD, GO) | (-8.2, -2) |
| EW has green, NS first | (YIELD, GO) | (-8.2, -2) |

- **First-mover advantage:** with equal queues and no signal, whoever moves first gets the better payoff.
- **Signal effect:** the red-light fine removes NS’s advantage when EW has green.
- **Non-credible threats:** EW might threaten to GO even if NS goes, but doing so would cost EW 100. Backward induction rules this out.

## Implementation and testing

The function `backward_induction(payoffs, first_mover)` in `extensive_form.py` returns the action indices for NS and EW. Ties go to the action listed first. Four tests in `test_person2.py` pass: NS first, EW first, EW green, and an invalid first mover.
