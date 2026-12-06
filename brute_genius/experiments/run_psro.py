#!/usr/bin/env python3
"""Minimal PSRO demonstration on a random payoff matrix."""

from __future__ import annotations

import numpy as np

from brute_genius.equilibrium.psro import PSRO


def main():
    n = 5
    # Synthetic zero-sum payoff matrix (row player)
    rng = np.random.default_rng(0)
    payoff = rng.normal(size=(n, n))
    payoff = (payoff - payoff.T) / 2  # enforce skew-symmetry

    def oracle(meta_strat: np.ndarray) -> np.ndarray:
        # Exact best response against the meta-strategy
        values = payoff @ meta_strat
        br = np.zeros(n)
        br[int(np.argmax(values))] = 1.0
        return br

    psro = PSRO(n_actions=n, best_response_oracle=oracle, max_iterations=10)
    population = psro.run()

    print(f"PSRO finished. Population size = {len(population)}")
    print("Final meta-strategy (average of population):")
    meta = np.mean(population, axis=0)
    meta /= meta.sum()
    print(np.round(meta, 3))


if __name__ == "__main__":
    main()
