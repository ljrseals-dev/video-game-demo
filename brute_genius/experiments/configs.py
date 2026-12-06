"""Shared experiment configuration helpers."""

from __future__ import annotations

from brute_genius.difficulty.tiers import DifficultyTier, TIER_PARAMS


def tier_config(tier: DifficultyTier | str) -> dict:
    if isinstance(tier, str):
        tier = DifficultyTier[tier.upper()]
    return dict(TIER_PARAMS[tier])


DEFAULT_EVAL_GAMES = 40
DEFAULT_SELFPLAY_EPISODES = 30
