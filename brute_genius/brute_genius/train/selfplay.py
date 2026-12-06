"""Simple self-play loop for generating experience or improving a population."""

from __future__ import annotations

from typing import Callable

import numpy as np

from brute_genius.env.interface import GameEnv
from brute_genius.agents.base import Agent


def play_episode(env: GameEnv, agents: list[Agent], max_steps: int = 200) -> dict:
    """
    Run one episode with the given agents (indexed by player).
    Returns a summary dict.
    """
    obs = env.reset()
    for a in agents:
        a.reset()

    history = []
    step = 0
    while not env.is_terminal() and step < max_steps:
        player = env.current_player()
        action = agents[player].select_action(env, obs)
        result = env.step(action)
        history.append(
            {
                "player": player,
                "action": action,
                "reward": result.reward,
                "done": result.done,
            }
        )
        obs = result.observation
        step += 1

    return {
        "steps": step,
        "outcome": env.outcome(),
        "history": history,
    }


def self_play(
    env_fn: Callable[[], GameEnv],
    agent_fn: Callable[[], Agent],
    n_episodes: int = 50,
) -> list[dict]:
    """Run n_episodes of agent-vs-agent self-play."""
    results = []
    for _ in range(n_episodes):
        env = env_fn()
        agents = [agent_fn() for _ in range(env.spec.n_players)]
        results.append(play_episode(env, agents))
    return results
