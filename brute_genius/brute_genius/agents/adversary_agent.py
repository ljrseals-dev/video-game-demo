"""CEM-based red-team / adversary policy.

A simple linear policy whose weights are optimised by the Cross-Entropy Method
to maximise exploitability of a frozen victim agent.
"""

from __future__ import annotations

from typing import Sequence

import numpy as np

from brute_genius.env.interface import GameEnv


class LinearPolicy:
    """Softmax linear policy over a flat observation."""

    def __init__(self, obs_dim: int, n_actions: int, weights: np.ndarray | None = None):
        self.obs_dim = obs_dim
        self.n_actions = n_actions
        if weights is None:
            self.weights = np.zeros((n_actions, obs_dim), dtype=np.float64)
        else:
            self.weights = weights.reshape(n_actions, obs_dim)

    def action_probs(self, obs: np.ndarray, legal: Sequence[int]) -> np.ndarray:
        logits = self.weights @ obs.astype(np.float64)
        # Mask illegal
        mask = np.full(self.n_actions, -1e9)
        mask[list(legal)] = 0.0
        logits = logits + mask
        logits -= logits.max()
        exp = np.exp(logits)
        return exp / exp.sum()

    def select(self, obs: np.ndarray, legal: Sequence[int]) -> int:
        probs = self.action_probs(obs, legal)
        return int(np.random.choice(self.n_actions, p=probs))


class AdversaryAgent:
    """
    Holds a LinearPolicy that can be updated by CEM (see train/red_team.py).
    """

    def __init__(self, obs_dim: int, n_actions: int, weights: np.ndarray | None = None):
        self.policy = LinearPolicy(obs_dim, n_actions, weights)

    def select_action(self, env: GameEnv, observation: np.ndarray | None = None) -> int:
        if observation is None:
            # best-effort observation
            if hasattr(env, "_obs"):
                observation = env._obs()
            else:
                observation = np.zeros(self.policy.obs_dim, dtype=np.float32)
        legal = list(env.legal_actions())
        return self.policy.select(observation, legal)

    def reset(self) -> None:
        pass
