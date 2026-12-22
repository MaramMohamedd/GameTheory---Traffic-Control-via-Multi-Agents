import pytest

from traffic_game.extensive_form import backward_induction
from traffic_game.payoffs import ACTIONS, build_payoffs


def solve(first_mover, green=None):
    result = backward_induction(build_payoffs((3, 3), green=green), first_mover)
    return tuple(ACTIONS[i] for i in result)


def test_ns_moves_first():
    assert solve(0) == ("GO", "YIELD")


def test_ew_moves_first():
    assert solve(1) == ("YIELD", "GO")


def test_red_light_stops_first_mover_from_going():
    assert solve(0, green="EW") == ("YIELD", "GO")


def test_invalid_first_mover():
    with pytest.raises(ValueError):
        backward_induction(build_payoffs((3, 3)), first_mover=2)
