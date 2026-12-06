"""Fictitious-play meta-equilibrium and simple exploitability helpers."""

from __future__ import annotations

import numpy as np


class FictitiousPlay:
    """
    Tracks the empirical average strategy of an opponent (or of self)
    and maintains a best-response counter.
    """

    def __init__(self, n_actions: int):
        self.n = n_actions
        self.counts = np.zeros(n_actions, dtype=np.float64)
        self.total = 0.0

    def observe(self, policy: np.ndarray) -> None:
        """Accumulate a policy (or one-hot action) into the average."""
        self.counts += policy
        self.total += 1.0

    def average_strategy(self) -> np.ndarray:
        if self.total == 0:
            return np.ones(self.n) / self.n
        return self.counts / self.total

    def reset(self) -> None:
        self.counts[:] = 0.0
        self.total = 0.0


def exploitability(payoff_matrix: np.ndarray, strategy: np.ndarray) -> float:
    """
    Compute exploitability of a strategy against a known payoff matrix
    (row player payoffs). Lower is better; 0 is a Nash equilibrium.
    """
    # Best response value for the column player (minimising)
    # and for the row player (maximising)
    row_br = payoff_matrix @ strategy
    col_br = strategy @ payoff_matrix
    # Exploitability = max_row value - min_col value (for zero-sum)
    return float(row_br.max() - col_br.min())
