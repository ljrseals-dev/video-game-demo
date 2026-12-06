"""Difficulty tier definitions — Novice / Hard / Expert / All-Star."""

from __future__ import annotations

from enum import Enum, auto


class DifficultyTier(Enum):
    NOVICE = auto()
    HARD = auto()
    EXPERT = auto()
    ALL_STAR = auto()


# Explicit, reproducible parameter maps.
# These are the primary “knobs” that turn a single planner into four distinct
# skill levels.
TIER_PARAMS: dict[DifficultyTier, dict] = {
    DifficultyTier.NOVICE: {
        "n_simulations": 50,
        "c_puct": 1.0,
        "temperature": 1.5,
        "execution_noise": 0.35,      # high chance of sub-optimal action
        "add_root_noise": True,
        "dirichlet_alpha": 0.5,
        "dirichlet_frac": 0.4,
        "description": "Shallow search, high execution noise, limited effective strength",
    },
    DifficultyTier.HARD: {
        "n_simulations": 200,
        "c_puct": 1.5,
        "temperature": 1.0,
        "execution_noise": 0.10,
        "add_root_noise": True,
        "dirichlet_alpha": 0.3,
        "dirichlet_frac": 0.25,
        "description": "Moderate search, small noise, full mechanics",
    },
    DifficultyTier.EXPERT: {
        "n_simulations": 800,
        "c_puct": 1.5,
        "temperature": 0.5,
        "execution_noise": 0.0,
        "add_root_noise": True,
        "dirichlet_alpha": 0.3,
        "dirichlet_frac": 0.25,
        "description": "Deep search, no execution noise, near-optimal evaluation",
    },
    DifficultyTier.ALL_STAR: {
        "n_simulations": 2000,
        "c_puct": 1.75,
        "temperature": 0.1,
        "execution_noise": 0.0,
        "add_root_noise": False,       # pure strength, no exploration noise
        "dirichlet_alpha": 0.3,
        "dirichlet_frac": 0.0,
        "description": "Maximum search budget, DDA disabled, benchmark reference",
    },
}


def describe_tier(tier: DifficultyTier) -> str:
    p = TIER_PARAMS[tier]
    return (
        f"{tier.name}: sims={p['n_simulations']}, "
        f"noise={p['execution_noise']}, temp={p['temperature']} — {p['description']}"
    )
