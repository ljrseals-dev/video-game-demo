"""Basic MCTS smoke tests on ToyDuel."""

import numpy as np

from brute_genius.env.toy_duel import ToyDuelEnv
from brute_genius.search.evaluator import UniformEvaluator
from brute_genius.search.mcts import MCTS


def test_mcts_returns_legal_action():
    env = ToyDuelEnv()
    env.reset()
    mcts = MCTS(evaluator=UniformEvaluator(3), n_simulations=30, add_root_noise=False)
    action, policy = mcts.run(env)
    assert action in env.legal_actions()
    assert policy.shape == (3,)
    assert np.isclose(policy.sum(), 1.0)


def test_mcts_clone_does_not_mutate_original():
    env = ToyDuelEnv()
    env.reset()
    hp_before = list(env._hp)
    mcts = MCTS(evaluator=UniformEvaluator(3), n_simulations=20)
    mcts.run(env)
    assert list(env._hp) == hp_before
