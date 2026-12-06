"""Tier-configurable MCTS agent."""

from __future__ import annotations

import argparse

import numpy as np

from brute_genius.difficulty.tiers import DifficultyTier, TIER_PARAMS
from brute_genius.env.interface import GameEnv
from brute_genius.search.evaluator import UniformEvaluator
from brute_genius.search.mcts import MCTS


class MCTSAgent:
    def __init__(
        self,
        tier: DifficultyTier | str = DifficultyTier.HARD,
        action_space_size: int = 3,
        **overrides,
    ):
        if isinstance(tier, str):
            tier = DifficultyTier[tier.upper()]
        params = dict(TIER_PARAMS[tier])
        params.update(overrides)

        self.tier = tier
        self.mcts = MCTS(
            evaluator=UniformEvaluator(action_space_size),
            n_simulations=params["n_simulations"],
            c_puct=params.get("c_puct", 1.5),
            temperature=params.get("temperature", 1.0),
            add_root_noise=params.get("add_root_noise", True),
            dirichlet_alpha=params.get("dirichlet_alpha", 0.3),
            dirichlet_frac=params.get("dirichlet_frac", 0.25),
        )
        self.execution_noise = params.get("execution_noise", 0.0)

    def select_action(self, env: GameEnv, observation: np.ndarray | None = None) -> int:
        action, _policy = self.mcts.run(env)
        # Optional execution noise: randomly flip to another legal action
        if self.execution_noise > 0 and np.random.random() < self.execution_noise:
            legal = list(env.legal_actions())
            if len(legal) > 1:
                candidates = [a for a in legal if a != action]
                if candidates:
                    action = int(np.random.choice(candidates))
        return action

    def reset(self) -> None:
        pass


def main():
    parser = argparse.ArgumentParser(description="MCTS agent demo on ToyDuel")
    parser.add_argument(
        "--tier",
        default="hard",
        choices=[t.name.lower() for t in DifficultyTier],
    )
    args = parser.parse_args()

    from brute_genius.env.toy_duel import ToyDuelEnv

    env = ToyDuelEnv()
    agent = MCTSAgent(tier=args.tier, action_space_size=env.spec.action_space_size)
    obs = env.reset()
    agent.reset()

    print(f"ARBITER // MCTS AGENT  tier={args.tier.upper()}")
    print(f"simulations={agent.mcts.n_simulations}  noise={agent.execution_noise}\n")

    step = 0
    while not env.is_terminal() and step < 40:
        action = agent.select_action(env, obs)
        result = env.step(action)
        print(f"step {step:02d}  player={env.current_player()}  action={action}  "
              f"reward={result.reward:.1f}  done={result.done}")
        obs = result.observation
        step += 1

    if env.outcome() is not None:
        print(f"\nOutcome: {env.outcome()}")


if __name__ == "__main__":
    main()
