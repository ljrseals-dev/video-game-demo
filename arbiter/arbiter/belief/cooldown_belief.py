"""Discrete Bayesian filter over a hidden opponent 'cooldown' / state variable.

Useful when the opponent has a latent resource (ability cooldown, ammo, stance)
that is not directly observed.
"""

from __future__ import annotations

import numpy as np


class CooldownBelief:
    """
    Maintains a categorical distribution over `n_states` latent states.

    A simple transition model + observation likelihood can be supplied;
    by default the belief performs a mild diffusion each update.
    """

    def __init__(self, n_states: int = 4, diffusion: float = 0.05):
        self.n = n_states
        self.diffusion = diffusion
        self.belief = np.ones(n_states) / n_states

    def reset(self) -> None:
        self.belief = np.ones(self.n) / self.n

    def update(self, observation: np.ndarray, likelihood: np.ndarray | None = None) -> None:
        """
        Parameters
        ----------
        observation : ignored by the default model (placeholder for richer models)
        likelihood : optional array of shape (n_states,) giving p(obs | state)
        """
        # Mild diffusion (transition)
        prior = (1 - self.diffusion) * self.belief + self.diffusion / self.n

        if likelihood is None:
            # No informative observation → just diffuse
            self.belief = prior
            return

        likelihood = np.asarray(likelihood, dtype=np.float64)
        if likelihood.shape != (self.n,):
            raise ValueError("likelihood must have shape (n_states,)")
        posterior = prior * likelihood
        s = posterior.sum()
        if s > 0:
            self.belief = posterior / s
        else:
            self.belief = prior

    def most_likely(self) -> int:
        return int(np.argmax(self.belief))

    def entropy(self) -> float:
        p = self.belief + 1e-12
        return float(-(p * np.log(p)).sum())
