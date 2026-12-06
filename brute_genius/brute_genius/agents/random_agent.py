"""Uniform random legal-action agent."""

from __future__ import annotations

import random

import numpy as np

from brute_genius.env.interface import GameEnv


class RandomAgent:
    def select_action(self, env: GameEnv, observation: np.ndarray | None = None) -> int:
        legal = list(env.legal_actions())
        if not legal:
            raise RuntimeError("No legal actions")
        return random.choice(legal)

    def reset(self) -> None:
        pass
