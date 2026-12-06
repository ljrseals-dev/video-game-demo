"""PUCT Monte-Carlo Tree Search with negamax backup and optional root Dirichlet noise."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Sequence

import numpy as np

from brute_genius.env.interface import GameEnv
from brute_genius.search.evaluator import Evaluator, UniformEvaluator


@dataclass
class Node:
    prior: float = 0.0
    visit_count: int = 0
    value_sum: float = 0.0
    children: dict[int, "Node"] = field(default_factory=dict)
    is_expanded: bool = False

    @property
    def q(self) -> float:
        if self.visit_count == 0:
            return 0.0
        return self.value_sum / self.visit_count

    def uct(self, parent_visits: int, c_puct: float) -> float:
        if self.visit_count == 0:
            return float("inf")
        u = c_puct * self.prior * math.sqrt(parent_visits) / (1 + self.visit_count)
        return self.q + u


class MCTS:
    """
    Standard single-player-to-move PUCT MCTS.
    Designed for zero-sum two-player games (negamax backup).
    """

    def __init__(
        self,
        evaluator: Evaluator | None = None,
        *,
        n_simulations: int = 100,
        c_puct: float = 1.5,
        dirichlet_alpha: float = 0.3,
        dirichlet_frac: float = 0.25,
        temperature: float = 1.0,
        add_root_noise: bool = True,
    ):
        self.evaluator = evaluator
        self.n_simulations = n_simulations
        self.c_puct = c_puct
        self.dirichlet_alpha = dirichlet_alpha
        self.dirichlet_frac = dirichlet_frac
        self.temperature = temperature
        self.add_root_noise = add_root_noise

    def run(self, env: GameEnv) -> tuple[int, np.ndarray]:
        """
        Run MCTS from the current state of `env`.

        Returns
        -------
        action : int
            Selected action (sampled or argmax depending on temperature).
        policy : np.ndarray
            Visit-count distribution over the full action space.
        """
        if self.evaluator is None:
            self.evaluator = UniformEvaluator(env.spec.action_space_size)

        root = Node()
        self._expand(root, env)

        if self.add_root_noise and root.children:
            self._add_dirichlet_noise(root)

        for _ in range(self.n_simulations):
            self._simulate(root, env.clone())

        # Build policy from visit counts
        policy = np.zeros(env.spec.action_space_size, dtype=np.float64)
        for a, child in root.children.items():
            policy[a] = child.visit_count
        if policy.sum() > 0:
            policy /= policy.sum()

        action = self._select_action(policy, list(root.children.keys()))
        return action, policy

    # ------------------------------------------------------------------
    def _simulate(self, node: Node, env: GameEnv) -> float:
        if env.is_terminal():
            outcome = env.outcome()
            assert outcome is not None
            # value from the perspective of the player who just moved
            # (i.e. the opponent of current_player)
            return -float(outcome[env.current_player()])

        if not node.is_expanded:
            return self._expand(node, env)

        # Select
        action, child = self._select_child(node)
        result = env.step(action)
        # Negamax: value for the player who just acted is the negative of
        # the value returned by the recursive call (which is from the next player's view)
        value = -self._simulate(child, env)
        child.value_sum += value
        child.visit_count += 1
        return value

    def _expand(self, node: Node, env: GameEnv) -> float:
        obs = env._obs() if hasattr(env, "_obs") else np.zeros(env.spec.observation_shape)
        # Prefer a proper observation method if the env exposes one
        if hasattr(env, "reset") and not hasattr(env, "_last_obs"):
            # Fallback: many envs keep state internally; we rely on clone fidelity
            pass
        legal = list(env.legal_actions())
        value, prior = self.evaluator.evaluate(
            getattr(env, "_last_obs", np.zeros(env.spec.observation_shape, dtype=np.float32)),
            legal,
        )
        # Better: try to get a real observation
        try:
            # ToyDuel and similar expose _obs
            if hasattr(env, "_obs"):
                obs = env._obs()
                value, prior = self.evaluator.evaluate(obs, legal)
        except Exception:
            pass

        for a in legal:
            node.children[a] = Node(prior=float(prior[a]))
        node.is_expanded = True
        return value

    def _select_child(self, node: Node) -> tuple[int, Node]:
        best_score = -float("inf")
        best_action = -1
        best_child = None
        parent_visits = node.visit_count or 1
        for a, child in node.children.items():
            score = child.uct(parent_visits, self.c_puct)
            if score > best_score:
                best_score = score
                best_action = a
                best_child = child
        assert best_child is not None
        return best_action, best_child

    def _add_dirichlet_noise(self, root: Node) -> None:
        actions = list(root.children.keys())
        if not actions:
            return
        noise = np.random.dirichlet([self.dirichlet_alpha] * len(actions))
        for a, n in zip(actions, noise):
            child = root.children[a]
            child.prior = (1 - self.dirichlet_frac) * child.prior + self.dirichlet_frac * n

    def _select_action(self, policy: np.ndarray, legal: Sequence[int]) -> int:
        if self.temperature <= 1e-6:
            # Greedy
            best = -1
            best_p = -1.0
            for a in legal:
                if policy[a] > best_p:
                    best_p = policy[a]
                    best = a
            return best
        # Sample
        probs = policy[list(legal)].astype(np.float64)
        probs = probs ** (1.0 / self.temperature)
        probs /= probs.sum()
        return int(np.random.choice(list(legal), p=probs))
