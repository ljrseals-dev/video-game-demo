"""Regression: search must take an immediate win."""
import numpy as np

from arbiter.env.toy_duel import ToyDuelEnv
from arbiter.search.mcts import MCTS


def test_mcts_takes_immediate_win():
    np.random.seed(0)
    env = ToyDuelEnv()
    env.reset()
    env._hp = [10, 2]
    mcts = MCTS(n_simulations=200, temperature=0.0, add_root_noise=False)
    action, _ = mcts.run(env)
    assert action in (0, 1)
