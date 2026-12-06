"""Base agent interface."""

from __future__ import annotations

from typing import Protocol

import numpy as np

from brute_genius.env.interface import GameEnv


class Agent(Protocol):
    def select_action(self, env: GameEnv, observation: np.ndarray | None = None) -> int:
        """Choose an action given the current environment state."""
        ...

    def reset(self) -> None:
        """Called at the start of an episode."""
        ...
