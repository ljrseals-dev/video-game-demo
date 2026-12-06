"""BruteGenius — composition of belief tracking + MCTS + meta-equilibrium.

This is the high-level autonomous agent that ties the package together.
"""

from __future__ import annotations

from typing import Sequence

import numpy as np

from brute_genius.belief.cooldown_belief import CooldownBelief
from brute_genius.difficulty.tiers import DifficultyTier, TIER_PARAMS
from brute_genius.env.interface import GameEnv
from brute_genius.equilibrium.meta import FictitiousPlay
from brute_genius.search.evaluator import UniformEvaluator
from brute_genius.search.mcts import MCTS


class BruteGeniusAgent:
    """
    Autonomous agent that:
      1. Maintains a discrete Bayesian belief over hidden opponent state.
      2. Runs PUCT MCTS with a strength dictated by the current difficulty tier.
      3. Optionally mixes strategies via fictitious-play meta-equilibrium.
    """

    def __init__(
        self,
        tier: DifficultyTier | str = DifficultyTier.EXPERT,
        action_space_size: int = 3,
        n_belief_states: int = 4,
        use_meta: bool = True,
    ):
        if isinstance(tier, str):
            tier = DifficultyTier[tier.upper()]
        self.tier = tier
        params = TIER_PARAMS[tier]

        self.belief = CooldownBelief(n_states=n_belief_states)
        self.mcts = MCTS(
            evaluator=UniformEvaluator(action_space_size),
            n_simulations=params["n_simulations"],
            c_puct=params.get("c_puct", 1.5),
            temperature=params.get("temperature", 0.5),
            add_root_noise=params.get("add_root_noise", True),
        )
        self.execution_noise = params.get("execution_noise", 0.0)
        self.use_meta = use_meta
        self.meta = FictitiousPlay(n_actions=action_space_size) if use_meta else None
        self._last_policy: np.ndarray | None = None

    def select_action(self, env: GameEnv, observation: np.ndarray | None = None) -> int:
        # 1. Update belief from the latest observation (if any signal is present)
        if observation is not None:
            self.belief.update(observation)

        # 2. Run search
        action, policy = self.mcts.run(env)
        self._last_policy = policy

        # 3. Optional meta-equilibrium mixing
        if self.use_meta and self.meta is not None:
            self.meta.observe(policy)
            mixed = self.meta.average_strategy()
            # Sample from the mixed strategy restricted to legal actions
            legal = list(env.legal_actions())
            probs = mixed[legal]
            probs = probs / probs.sum()
            action = int(np.random.choice(legal, p=probs))

        # 4. Execution noise (difficulty)
        if self.execution_noise > 0 and np.random.random() < self.execution_noise:
            legal = list(env.legal_actions())
            if len(legal) > 1:
                candidates = [a for a in legal if a != action]
                if candidates:
                    action = int(np.random.choice(candidates))
        return action

    def reset(self) -> None:
        self.belief.reset()
        if self.meta is not None:
            self.meta.reset()
        self._last_policy = None
