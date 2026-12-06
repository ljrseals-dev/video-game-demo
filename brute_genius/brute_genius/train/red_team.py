"""Cross-Entropy Method (CEM) adversarial policy search against a frozen victim."""

from __future__ import annotations

from typing import Callable

import numpy as np

from brute_genius.agents.adversary_agent import AdversaryAgent, LinearPolicy
from brute_genius.agents.base import Agent
from brute_genius.env.interface import GameEnv
from brute_genius.train.selfplay import play_episode


def cem_attack(
    env_fn: Callable[[], GameEnv],
    victim: Agent,
    *,
    obs_dim: int,
    n_actions: int,
    n_iterations: int = 15,
    population: int = 30,
    elite_frac: float = 0.2,
    n_episodes_per_candidate: int = 4,
) -> AdversaryAgent:
    """
    Optimise a linear adversary policy to maximise the victim's loss
    (i.e. to minimise the victim's expected outcome).
    """
    n_elite = max(2, int(population * elite_frac))
    weight_dim = n_actions * obs_dim
    mean = np.zeros(weight_dim)
    std = np.ones(weight_dim) * 0.5

    best_weights = mean.copy()
    best_score = -np.inf

    for it in range(n_iterations):
        # Sample population
        samples = np.random.randn(population, weight_dim) * std + mean
        scores = []

        for s in samples:
            adv = AdversaryAgent(obs_dim, n_actions, weights=s)
            # Victim is always player 0; adversary is player 1
            ep_scores = []
            for _ in range(n_episodes_per_candidate):
                env = env_fn()
                # We want to maximise adversary's outcome (= -victim's outcome)
                result = play_episode(env, [victim, adv])
                outcome = result["outcome"]
                if outcome is not None:
                    ep_scores.append(float(outcome[1]))  # adversary's utility
                else:
                    ep_scores.append(0.0)
            scores.append(np.mean(ep_scores))

        scores = np.array(scores)
        elite_idx = np.argsort(scores)[-n_elite:]
        elite = samples[elite_idx]
        mean = elite.mean(axis=0)
        std = elite.std(axis=0) + 1e-6

        if scores[elite_idx[-1]] > best_score:
            best_score = scores[elite_idx[-1]]
            best_weights = elite[-1].copy()

        print(f"[CEM] iter {it:02d}  best_elite={scores[elite_idx[-1]]:.3f}  "
              f"mean_elite={scores[elite_idx].mean():.3f}")

    return AdversaryAgent(obs_dim, n_actions, weights=best_weights)
