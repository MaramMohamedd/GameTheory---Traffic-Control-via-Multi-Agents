from traffic_game.dominance import iesds
from traffic_game.environment import TrafficEnvironment
from traffic_game.payoffs import ACTIONS, build_payoffs

NAMES = (ACTIONS, ACTIONS)


def test_no_signal_leaves_go_and_yield():
    for q in ((0, 0), (3, 3), (20, 1)):
        assert iesds(build_payoffs(q), NAMES)[1] == [["GO", "YIELD"]] * 2


def test_green_light_solves_the_game():
    assert iesds(build_payoffs((3, 3), "NS"), NAMES)[1] == [["GO"], ["YIELD"]]
    assert iesds(build_payoffs((3, 3), "EW"), NAMES)[1] == [["YIELD"], ["GO"]]


def test_queues_never_negative():
    env = TrafficEnvironment(arrival_rates=(0, 0))
    for _ in range(5):
        env.step(("GO", "STOP"))
    assert env.queues == [0, 3]
