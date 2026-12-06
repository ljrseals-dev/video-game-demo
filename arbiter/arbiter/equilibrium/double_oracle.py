"""Predictive Double Oracle with strategy-admission as a bandit problem.

A lightweight sketch that admits new pure strategies when they improve
the current equilibrium value.
"""

from __future__ import annotations

from typing import Callable

import numpy as np


class DoubleOracle:
    """
    Parameters
    ----------
    payoff_fn : callable(i, j) -> float
        Returns the payoff of pure strategy i against pure strategy j
        (from the row player's perspective).
    n_seed_strategies : int
        How many initial pure strategies to start with.
    max_strategies : int
        Cap on the size of the active strategy set.
    """

    def __init__(
        self,
        payoff_fn: Callable[[int, int], float],
        n_seed_strategies: int = 3,
        max_strategies: int = 20,
    ):
        self.payoff_fn = payoff_fn
        self.active: list[int] = list(range(n_seed_strategies))
        self.max_strategies = max_strategies
        self.history: list[dict] = []

    def _payoff_matrix(self) -> np.ndarray:
        n = len(self.active)
        M = np.zeros((n, n))
        for i, si in enumerate(self.active):
            for j, sj in enumerate(self.active):
                M[i, j] = self.payoff_fn(si, sj)
        return M

    def solve_zero_sum(self, M: np.ndarray) -> tuple[np.ndarray, np.ndarray, float]:
        """Very small zero-sum solver via fictitious play (sufficient for demo)."""
        n = M.shape[0]
        row_counts = np.ones(n)
        col_counts = np.ones(n)
        for _ in range(2000):
            row_avg = row_counts / row_counts.sum()
            col_avg = col_counts / col_counts.sum()
            # Best responses
            row_br = int(np.argmax(M @ col_avg))
            col_br = int(np.argmin(row_avg @ M))
            row_counts[row_br] += 1
            col_counts[col_br] += 1
        row_s = row_counts / row_counts.sum()
        col_s = col_counts / col_counts.sum()
        value = float(row_s @ M @ col_s)
        return row_s, col_s, value

    def step(self, candidate: int) -> bool:
        """
        Try admitting `candidate`. Returns True if it was accepted.
        """
        if candidate in self.active or len(self.active) >= self.max_strategies:
            return False
        # Evaluate improvement
        M_old = self._payoff_matrix()
        _, _, v_old = self.solve_zero_sum(M_old)

        self.active.append(candidate)
        M_new = self._payoff_matrix()
        _, _, v_new = self.solve_zero_sum(M_new)

        # Accept if the value changes meaningfully (row player improves or
        # equilibrium moves). Simple heuristic for the sketch.
        accepted = abs(v_new - v_old) > 1e-4
        if not accepted:
            self.active.pop()
        self.history.append({"candidate": candidate, "accepted": accepted, "value": v_new if accepted else v_old})
        return accepted
