"""Game environment protocol and core data types."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol, Sequence, runtime_checkable

import numpy as np


@dataclass(frozen=True)
class EnvSpec:
    """Static description of an environment."""

    name: str
    n_players: int
    action_space_size: int          # discrete for the current package
    observation_shape: tuple[int, ...]
    is_deterministic: bool = True
    is_perfect_info: bool = True
    max_episode_steps: int = 500


@dataclass
class StepResult:
    """Result of a single environment step."""

    observation: np.ndarray
    reward: float
    done: bool
    info: dict[str, Any] = field(default_factory=dict)
    # For multi-agent / zero-sum: rewards for all players after the step
    rewards: Sequence[float] | None = None


@runtime_checkable
class GameEnv(Protocol):
    """Minimal protocol every environment must satisfy."""

    spec: EnvSpec

    def reset(self, seed: int | None = None) -> np.ndarray:
        """Reset and return initial observation for the current player."""
        ...

    def step(self, action: int) -> StepResult:
        """Apply action for the current player and advance."""
        ...

    def legal_actions(self) -> Sequence[int]:
        """Actions legal in the current state."""
        ...

    def current_player(self) -> int:
        """Index of the player about to act (0-based)."""
        ...

    def clone(self) -> "GameEnv":
        """Deep copy for search tree expansion. Must be cheap and exact."""
        ...

    def is_terminal(self) -> bool:
        ...

    def outcome(self) -> Sequence[float] | None:
        """Terminal utilities for all players, or None if not terminal."""
        ...
