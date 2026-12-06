"""State evaluators used by MCTS.

Three flavours:
  - UniformEvaluator  : always returns 0 value + uniform prior
  - HeuristicEvaluator: user-supplied function
  - NeuralEvaluator   : optional torch network (guarded import)
"""

from __future__ import annotations

from typing import Callable, Protocol, Sequence

import numpy as np


class Evaluator(Protocol):
    def evaluate(self, observation: np.ndarray, legal_actions: Sequence[int]) -> tuple[float, np.ndarray]:
        """
        Returns
        -------
        value : float
            Scalar value estimate from the perspective of the player to move,
            typically in [-1, 1].
        prior : np.ndarray
            Probability distribution over *all* actions (illegal ones should
            be zero or near-zero). Length == action_space_size.
        """
        ...


class UniformEvaluator:
    """Uninformative prior + zero value. Useful baseline and for pure MCTS."""

    def __init__(self, action_space_size: int):
        self.n = action_space_size

    def evaluate(self, observation: np.ndarray, legal_actions: Sequence[int]) -> tuple[float, np.ndarray]:
        prior = np.zeros(self.n, dtype=np.float64)
        if legal_actions:
            prior[list(legal_actions)] = 1.0 / len(legal_actions)
        return 0.0, prior


class HeuristicEvaluator:
    """Wraps a user function (obs, legal) -> (value, prior_over_legal)."""

    def __init__(
        self,
        action_space_size: int,
        fn: Callable[[np.ndarray, Sequence[int]], tuple[float, np.ndarray]],
    ):
        self.n = action_space_size
        self.fn = fn

    def evaluate(self, observation: np.ndarray, legal_actions: Sequence[int]) -> tuple[float, np.ndarray]:
        value, prior_legal = self.fn(observation, legal_actions)
        prior = np.zeros(self.n, dtype=np.float64)
        if legal_actions:
            prior[list(legal_actions)] = prior_legal
            s = prior.sum()
            if s > 0:
                prior /= s
        return float(value), prior


class NeuralEvaluator:
    """
    Optional torch-based evaluator.
    Import of torch is deferred so the rest of the package works without it.
    """

    def __init__(self, action_space_size: int, model: "torch.nn.Module", device: str = "cpu"):
        try:
            import torch
        except ImportError as e:
            raise ImportError(
                "NeuralEvaluator requires torch. Install with: pip install brute-genius[torch]"
            ) from e
        self.torch = torch
        self.n = action_space_size
        self.model = model.to(device)
        self.device = device
        self.model.eval()

    def evaluate(self, observation: np.ndarray, legal_actions: Sequence[int]) -> tuple[float, np.ndarray]:
        with self.torch.no_grad():
            x = self.torch.from_numpy(observation).float().unsqueeze(0).to(self.device)
            value, logits = self.model(x)
            value = float(value.item())
            logits = logits.squeeze(0).cpu().numpy()
        prior = np.zeros(self.n, dtype=np.float64)
        if legal_actions:
            legal = list(legal_actions)
            # softmax only over legal moves
            exp = np.exp(logits[legal] - logits[legal].max())
            prior[legal] = exp / exp.sum()
        return value, prior
