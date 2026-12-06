"""Equilibrium helper tests."""

import numpy as np

from brute_genius.equilibrium.meta import FictitiousPlay, exploitability


def test_fictitious_play_average():
    fp = FictitiousPlay(3)
    fp.observe(np.array([1.0, 0.0, 0.0]))
    fp.observe(np.array([0.0, 1.0, 0.0]))
    avg = fp.average_strategy()
    assert np.allclose(avg, [0.5, 0.5, 0.0])


def test_exploitability_zero_for_equilibrium():
    # Matching pennies
    M = np.array([[1.0, -1.0], [-1.0, 1.0]])
    strat = np.array([0.5, 0.5])
    exp = exploitability(M, strat)
    assert exp < 1e-6
