"""Head-to-head evaluation between two agents."""

from __future__ import annotations

from typing import Callable

import numpy as np

from brute_genius.agents.base import Agent
from brute_genius.env.interface import GameEnv
from brute_genius.train.selfplay import play_episode


def evaluate(
    env_fn: Callable[[], GameEnv],
    agent_a: Agent,
    agent_b: Agent,
    n_games: int = 50,
    swap_sides: bool = True,
) -> dict:
    """
    Play `n_games` matches. If swap_sides is True, agents alternate
    starting positions so that first-player advantage is balanced.
    """
    wins = [0, 0]
    draws = 0
    total_steps = 0

    for i in range(n_games):
        env = env_fn()
        if swap_sides and i % 2 == 1:
            agents = [agent_b, agent_a]
            a_idx, b_idx = 1, 0
        else:
            agents = [agent_a, agent_b]
            a_idx, b_idx = 0, 1

        result = play_episode(env, agents)
        total_steps += result["steps"]
        outcome = result["outcome"]
        if outcome is None:
            draws += 1
            continue
        if outcome[a_idx] > outcome[b_idx]:
            wins[0] += 1
        elif outcome[b_idx] > outcome[a_idx]:
            wins[1] += 1
        else:
            draws += 1

    return {
        "agent_a_wins": wins[0],
        "agent_b_wins": wins[1],
        "draws": draws,
        "n_games": n_games,
        "agent_a_win_rate": wins[0] / n_games,
        "avg_steps": total_steps / n_games,
    }
