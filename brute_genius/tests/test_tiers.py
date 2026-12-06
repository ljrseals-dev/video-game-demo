"""Difficulty tier parameter sanity checks."""

from brute_genius.difficulty.tiers import DifficultyTier, TIER_PARAMS, describe_tier


def test_all_tiers_present():
    for t in DifficultyTier:
        assert t in TIER_PARAMS
        p = TIER_PARAMS[t]
        assert "n_simulations" in p
        assert "execution_noise" in p


def test_strength_ordering():
    """All-Star should have the highest simulation budget."""
    sims = {t: TIER_PARAMS[t]["n_simulations"] for t in DifficultyTier}
    assert sims[DifficultyTier.NOVICE] < sims[DifficultyTier.HARD]
    assert sims[DifficultyTier.HARD] < sims[DifficultyTier.EXPERT]
    assert sims[DifficultyTier.EXPERT] < sims[DifficultyTier.ALL_STAR]


def test_describe():
    text = describe_tier(DifficultyTier.EXPERT)
    assert "EXPERT" in text
    assert "sims=" in text
