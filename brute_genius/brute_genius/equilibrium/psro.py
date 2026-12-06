"""Policy-Space Response Oracles (PSRO) loop.

A minimal implementation that maintains a population of policies and
iteratively adds approximate best responses.
"""

from __future__ import annotations

from typing import Callable, Sequence

import numpy as np

from brute_genius.equilibrium.meta import FictitiousPlay


class PSRO:
    """
    Parameters
    ----------
    n_actions : int
    best_response_oracle : callable
        Given the current meta-strategy (average of population), returns a
        new policy (np.ndarray of shape (n_actions,)).
    """

    def __init__(
        self,
        n_actions: int,
        best_response_oracle: Callable[[np.ndarray], np.ndarray],
        max_iterations: int = 20,
    ):
        self.n = n_actions
        self.oracle = best_response_oracle
        self.max_iterations = max_iterations
        self.population: list[np.ndarray] = []
        self.meta = FictitiousPlay(n_actions)

    def run(self) -> list[np.ndarray]:
        # Start with uniform
        uniform = np.ones(self.n) / self.n
        self.population.append(uniform)
        self.meta.observe(uniform)

        for _ in range(self.max_iterations):
            meta_strat = self.meta.average_strategy()
            br = self.oracle(meta_strat)
            # Normalise
            br = np.clip(br, 0, None)
            if br.sum() > 0:
                br = br / br.sum()
            else:
                br = uniform
            self.population.append(br)
            self.meta.observe(br)

        return self.population
