import numpy as np

from traffic_game.beliefs_best_response import (
    EW, NS, best_response, repeated_play, update_belief)

# Sample payoffs for testing only (the real ones come from build_payoffs).
U_NS = np.array([[-10, 3, 3], [1, -1, 1], [-2, -2, -2]], dtype=float)
PAYOFFS = np.stack([U_NS, U_NS.T])


def test_update_belief():
    assert np.allclose(update_belief([1, 1, 1], 0)[1], [0.5, 0.25, 0.25])
    assert np.allclose(update_belief([0, 0, 0], 1)[1], [0, 1, 0])


def test_best_response_for_both_players():
    for player in (NS, EW):
        assert best_response(PAYOFFS, player, np.array([1, 0, 0])) == 1
        assert best_response(PAYOFFS, player, np.array([0, 1, 0])) == 0


def test_repeated_play_settles():
    # NS has seen EW yield; EW has seen NS go.
    history, _ = repeated_play(PAYOFFS, 30, [[0, 1, 0], [1, 0, 0]])
    assert history == [(0, 1)] * 30
