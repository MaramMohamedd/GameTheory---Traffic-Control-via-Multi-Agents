"""Person 5: simulation loop, plots and baselines. Figures are saved to results/.

Run:  python -m traffic_game.simulation_analytics
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .beliefs_best_response import best_response, update_belief
from .environment import TrafficEnvironment
from .equilibrium_solver import mixed_nash, pure_nash
from .extensive_form import backward_induction
from .payoffs import ACTIONS

STABLE_STEPS = 20  # coordinated steps in a row that count as converged


def run_simulation(env, policies, steps=200):
    """policies: two functions state -> action name. Return a list of step logs.

    A policy may also have an observe(opponent_action) method, used for learning.
    The environment is reset first, so equal seeds give equal arrivals.
    """
    state = env.reset()
    logs = []
    for _ in range(steps):
        actions = tuple(policy(state) for policy in policies)
        payoffs = env.payoff_matrix()
        profile = tuple(ACTIONS.index(a) for a in actions)
        next_state, rewards, info = env.step(actions)
        for p, policy in enumerate(policies):
            if hasattr(policy, "observe"):
                policy.observe(actions[1 - p])
        logs.append({"t": state["t"], "queues": state["queues"], "green": state["green"],
                     "actions": actions, "rewards": rewards,
                     "collision": info["collision"], "passed": info["passed"],
                     "queues_after": next_state["queues"],
                     "equilibrium": profile in pure_nash(payoffs)})
        state = next_state
    return logs


# ---------- policies: each factory returns (ns_policy, ew_policy) ----------

def random_policies(env, seed):
    """Baseline: every action is equally likely."""
    rngs = np.random.default_rng(seed).spawn(2)
    return tuple(lambda state, r=r: ACTIONS[r.integers(3)] for r in rngs)


def fixed_signal_policies(env, seed):
    """Baseline: obey a fixed-time light (GO on green, STOP on red)."""
    return tuple(lambda state, me=me: "GO" if state["green"] == me else "STOP"
                 for me in ("NS", "EW"))


def mixed_nash_policies(env, seed):
    """No communication: each agent samples its own mixed equilibrium strategy."""
    rngs = np.random.default_rng(seed).spawn(2)

    def make(player):
        def policy(state):
            payoffs = env.payoff_matrix()
            mixed = mixed_nash(payoffs)
            if not mixed:  # very long queues can leave only a pure equilibrium
                return ACTIONS[pure_nash(payoffs)[0][player]]
            probs = mixed[0][player]
            return ACTIONS[rngs[player].choice(3, p=probs / probs.sum())]
        return policy

    return make(0), make(1)


def coordinated_nash_policies(env, seed):
    """Shared rule: play the pure equilibrium where the longer queue goes."""
    def make(player):
        def policy(state):
            ns_queue, ew_queue = state["queues"]
            wanted = 0 if ns_queue >= ew_queue else 1
            equilibria = pure_nash(env.payoff_matrix())
            chosen = next((e for e in equilibria if ACTIONS[e[wanted]] == "GO"),
                          equilibria[0])
            return ACTIONS[chosen[player]]
        return policy

    return make(0), make(1)


def sequential_policies(env, seed):
    """The longer queue moves first and the other replies (Person 2)."""
    def make(player):
        def policy(state):
            ns_queue, ew_queue = state["queues"]
            first = 0 if ns_queue >= ew_queue else 1
            return ACTIONS[backward_induction(env.payoff_matrix(), first)[player]]
        return policy

    return make(0), make(1)


class LearningPolicy:
    """Best response to beliefs about the opponent (uses Person 3's functions)."""

    def __init__(self, env, player, rng):
        self.env, self.player = env, player
        # Random prior counts, so the two learners do not start identical.
        self.counts = rng.random(3)
        self.belief = self.counts / self.counts.sum()

    def __call__(self, state):
        return ACTIONS[best_response(self.env.payoff_matrix(), self.player, self.belief)]

    def observe(self, opponent_action):
        self.counts, self.belief = update_belief(self.counts,
                                                 ACTIONS.index(opponent_action))


def learning_policies(env, seed):
    rng = np.random.default_rng(seed)
    return LearningPolicy(env, 0, rng), LearningPolicy(env, 1, rng)


# name -> (policy factory, signal period)
CONTROLLERS = {
    "Random": (random_policies, None),
    "Fixed signal": (fixed_signal_policies, 5),
    "Mixed Nash": (mixed_nash_policies, None),
    "Coordinated Nash": (coordinated_nash_policies, None),
    "Sequential": (sequential_policies, None),
    "Learning": (learning_policies, None),
}

SCENARIOS = {
    "Light (0.5, 0.5)": (0.5, 0.5),
    "Medium (1.0, 1.0)": (1.0, 1.0),
    "Heavy (1.4, 1.4)": (1.4, 1.4),
    "Unequal (2.0, 0.5)": (2.0, 0.5),
}


def available_controllers():
    """Leave out Learning while Person 3's functions are not implemented."""
    controllers = dict(CONTROLLERS)
    try:
        _, belief = update_belief(np.ones(3), 0)
        best_response(TrafficEnvironment().payoff_matrix(), 0, belief)
    except NotImplementedError:
        del controllers["Learning"]
    return controllers


# ---------- analysis ----------

def convergence_step(logs):
    """First step of a run of STABLE_STEPS pure-equilibrium steps, else None."""
    run = 0
    for i, log in enumerate(logs):
        run = run + 1 if log["equilibrium"] else 0
        if run == STABLE_STEPS:
            return i - STABLE_STEPS + 1
    return None


def metrics(logs):
    queues = np.array([log["queues_after"] for log in logs])
    passed = np.array([log["passed"] for log in logs]).sum()
    arrived = passed + queues[-1].sum() - sum(logs[0]["queues"])
    return {
        # Little's law: vehicle-steps spent queueing per arriving vehicle.
        "waiting": queues.sum() / max(arrived, 1),
        "queue": queues.sum(axis=1).mean(),
        "collisions": sum(log["collision"] for log in logs),
        "throughput": passed / len(logs),
        "converged_at": convergence_step(logs),
    }


def evaluate(arrival_rates, steps=200, seeds=range(30)):
    """Return {controller: (mean metrics, mean total queue per step)}."""
    results = {}
    for name, (factory, period) in available_controllers().items():
        rows, series = [], []
        for seed in seeds:
            env = TrafficEnvironment(arrival_rates, signal_period=period, seed=seed)
            logs = run_simulation(env, factory(env, seed + 1000), steps)
            rows.append(metrics(logs))
            series.append([sum(log["queues_after"]) for log in logs])
        mean = {key: float(np.mean([r[key] for r in rows]))
                for key in ("waiting", "queue", "collisions", "throughput")}
        reached = [r["converged_at"] for r in rows if r["converged_at"] is not None]
        mean["converged_runs"] = len(reached) / len(rows)
        mean["converged_at"] = float(np.mean(reached)) if reached else None
        results[name] = (mean, np.mean(series, axis=0))
    return results


def make_plots(all_results, out_dir="results"):
    out = Path(out_dir)
    out.mkdir(exist_ok=True)

    fig, axes = plt.subplots(2, 2, figsize=(11, 7), sharex=True)
    for ax, (scenario, results) in zip(axes.flat, all_results.items()):
        for name, (_, series) in results.items():
            ax.plot(series, label=name)
        ax.set_title(scenario)
        ax.set_yscale("symlog")
        ax.set_ylabel("Vehicles queued")
        ax.set_xlabel("Step")
    axes.flat[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "queue_length.png", dpi=150)
    plt.close(fig)

    for key, label in (("waiting", "Average waiting time (steps)"),
                       ("collisions", "Collisions per 200 steps")):
        fig, ax = plt.subplots(figsize=(10, 5))
        names = list(next(iter(all_results.values())))
        width = 0.8 / len(names)
        x = np.arange(len(all_results))
        for i, name in enumerate(names):
            ax.bar(x + i * width, [r[name][0][key] for r in all_results.values()],
                   width, label=name)
        ax.set_xticks(x + width * (len(names) - 1) / 2, list(all_results))
        ax.set_ylabel(label)
        ax.legend()
        fig.tight_layout()
        fig.savefig(out / f"{key}.png", dpi=150)
        plt.close(fig)


def main():
    all_results = {name: evaluate(rates) for name, rates in SCENARIOS.items()}
    for scenario, results in all_results.items():
        print(f"\n{scenario}")
        print(f"{'controller':<18}{'waiting':>9}{'queue':>9}{'collisions':>12}"
              f"{'passed/step':>13}{'converged':>11}{'at step':>9}")
        for name, (m, _) in results.items():
            at = "-" if m["converged_at"] is None else f"{m['converged_at']:.0f}"
            print(f"{name:<18}{m['waiting']:>9.2f}{m['queue']:>9.2f}{m['collisions']:>12.2f}"
                  f"{m['throughput']:>13.2f}{m['converged_runs']:>11.0%}{at:>9}")
    make_plots(all_results)


if __name__ == "__main__":
    main()
