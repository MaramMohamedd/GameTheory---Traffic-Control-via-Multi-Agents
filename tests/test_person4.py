import numpy as np
import pytest

from traffic_game.equilibrium_solver import mixed_nash, pure_nash
from traffic_game.payoffs import ACTIONS, build_payoffs

GO, YIELD, STOP = range(len(ACTIONS))


def test_equal_queues_no_signal():
    game = build_payoffs((3, 3))
    assert pure_nash(game) == [(GO, YIELD), (YIELD, GO)]
    [(p, q)] = mixed_nash(game)
    np.testing.assert_allclose(p, [3.9 / 95.7, 91.8 / 95.7, 0])
    np.testing.assert_allclose(q, p)


@pytest.mark.parametrize("green, expected", [("NS", (GO, YIELD)), ("EW", (YIELD, GO))])
def test_signal_leaves_one_equilibrium(green, expected):
    game = build_payoffs((3, 3), green=green)
    assert pure_nash(game) == [expected]
    assert mixed_nash(game) == []


@pytest.mark.parametrize("queues, emergency", [
    ((0, 0), (False, False)),
    ((8, 1), (False, False)),
    ((3, 3), (True, False)),
    ((20, 20), (False, False)),
])
def test_no_signal_keeps_three_equilibria(queues, emergency):
    game = build_payoffs(queues, emergency=emergency)
    assert pure_nash(game) == [(GO, YIELD), (YIELD, GO)]
    [(p, q)] = mixed_nash(game)
    assert p.sum() == pytest.approx(1) and q.sum() == pytest.approx(1)
    assert p[STOP] == q[STOP] == 0


def test_no_pure_equilibrium_gives_uniform_mix():
    a = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]], dtype=float)
    game = np.stack([a, -a])
    assert pure_nash(game) == []
    [(p, q)] = mixed_nash(game)
    np.testing.assert_allclose(p, [1 / 3] * 3)
    np.testing.assert_allclose(q, [1 / 3] * 3)
