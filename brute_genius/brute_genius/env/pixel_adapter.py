"""Frame-stack + action-repeat wrapper for pixel-based real games.

This is a thin adapter that turns a raw frame-producing environment into
something closer to the GameEnv protocol used by the rest of the package.
It does **not** implement a full Gymnasium-compatible env; it is intentionally
minimal so it can sit in front of proprietary game hooks.
"""

from __future__ import annotations

from collections import deque
from typing import Any, Callable, Sequence

import numpy as np

from brute_genius.env.interface import EnvSpec, StepResult


class PixelAdapter:
    """
    Wraps a callable game interface that yields RGB frames.

    Expected underlying API (user-supplied):
        reset() -> np.ndarray (H, W, 3)
        step(action: int) -> (frame, reward, done, info)
        legal_actions() -> Sequence[int]
    """

    def __init__(
        self,
        raw_env: Any,
        *,
        frame_stack: int = 4,
        action_repeat: int = 1,
        downsample: tuple[int, int] | None = (84, 84),
        name: str = "pixel_game",
        n_actions: int = 18,
    ):
        self.raw = raw_env
        self.frame_stack = frame_stack
        self.action_repeat = action_repeat
        self.downsample = downsample
        self._stack: deque[np.ndarray] = deque(maxlen=frame_stack)

        obs_shape = (frame_stack,) + (downsample or (84, 84))
        self.spec = EnvSpec(
            name=name,
            n_players=1,  # typically single-agent from the controller's view
            action_space_size=n_actions,
            observation_shape=obs_shape,
            is_deterministic=False,
            is_perfect_info=False,
        )

    def _process(self, frame: np.ndarray) -> np.ndarray:
        if frame.ndim == 3 and frame.shape[-1] == 3:
            # simple luminance
            frame = (0.299 * frame[..., 0] + 0.587 * frame[..., 1] + 0.114 * frame[..., 2]).astype(np.float32)
        if self.downsample is not None:
            # nearest-neighbour downsample without extra deps
            h, w = self.downsample
            ys = (np.linspace(0, frame.shape[0] - 1, h)).astype(int)
            xs = (np.linspace(0, frame.shape[1] - 1, w)).astype(int)
            frame = frame[ys][:, xs]
        return frame / 255.0

    def reset(self, seed: int | None = None) -> np.ndarray:
        frame = self.raw.reset()
        proc = self._process(frame)
        self._stack.clear()
        for _ in range(self.frame_stack):
            self._stack.append(proc)
        return np.stack(self._stack, axis=0)

    def step(self, action: int) -> StepResult:
        total_reward = 0.0
        done = False
        info: dict = {}
        frame = None
        for _ in range(self.action_repeat):
            frame, reward, done, info = self.raw.step(action)
            total_reward += reward
            if done:
                break
        assert frame is not None
        proc = self._process(frame)
        self._stack.append(proc)
        obs = np.stack(self._stack, axis=0)
        return StepResult(observation=obs, reward=total_reward, done=done, info=info)

    def legal_actions(self) -> Sequence[int]:
        if hasattr(self.raw, "legal_actions"):
            return self.raw.legal_actions()
        return list(range(self.spec.action_space_size))
