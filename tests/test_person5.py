import numpy as np

from traffic_game import simulation_analytics as sim
from traffic_game.environment import TrafficEnvironment


def run(factory, period=None, seed=1, steps=100):
    env = TrafficEnvironment(signal_period=period, seed=seed)
    return sim.run_simulation(env, factory(env, seed), steps)


def test_one_log_per_step():
    assert len(run(sim.random_policies, steps=25)) == 25


def test_same_seed_gives_same_run():
    assert run(sim.mixed_nash_policies) == run(sim.mixed_nash_policies)


def test_fixed_signal_and_coordinated_never_collide():
    for factory, period in ((sim.fixed_signal_policies, 5),
                            (sim.coordinated_nash_policies, None)):
        assert sim.metrics(run(factory, period))["collisions"] == 0


def test_coordinated_is_in_equilibrium_from_the_start():
    assert sim.convergence_step(run(sim.coordinated_nash_policies)) == 0


def test_learning_policy_uses_person3_interface(monkeypatch):
    """Stand-ins for Person 3's functions, to check that the wiring works."""
    def update(counts, observed):
        counts = counts + np.eye(3)[observed]
        return counts, counts / counts.sum()

    def respond(payoffs, player, belief):
        own = payoffs[player] if player == 0 else payoffs[player].T
        return int(np.argmax(own @ belief))

    monkeypatch.setattr(sim, "update_belief", update)
    monkeypatch.setattr(sim, "best_response", respond)
    assert "Learning" in sim.available_controllers()
    assert len(run(sim.learning_policies)) == 100
