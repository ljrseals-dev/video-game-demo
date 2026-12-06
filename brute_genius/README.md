# Brute Genius

Logic-driven autonomous game agents with tunable difficulty (Novice → All-Star).

This package implements the core ideas of the ARBITER research line:

- **Search-based** agents (PUCT MCTS with configurable strength)
- **Record-and-playback** baseline (non-autonomous)
- **Meta-equilibrium** / PSRO / Double Oracle machinery
- **Belief** tracking over hidden opponent state
- **Difficulty tiers** as first-class, reproducible parameters
- **Red-team** adversarial policy search (CEM)

## Install

```bash
cd brute_genius
pip install -e .
# optional neural evaluators
pip install -e ".[torch]"
```

## Quick Demo

```bash
python -m brute_genius.agents.mcts_agent --tier novice
python -m brute_genius.agents.mcts_agent --tier all_star
python -m brute_genius.agents.record_playback   # non-autonomous baseline
```

## Package Layout

```
brute_genius/
├── env/           # GameEnv protocol, toy duel, pixel adapter
├── search/        # Evaluators + PUCT MCTS
├── agents/        # Random, Record-Playback, MCTS, Adversary, BruteGenius
├── equilibrium/   # Fictitious play, PSRO, Double Oracle
├── belief/        # Bayesian cooldown / hidden-state filter
├── difficulty/    # Novice / Hard / Expert / All-Star parameter maps
├── train/         # Self-play + CEM red-team
└── eval/          # Head-to-head + reporting
```

## Design Principles

1. Every agent that claims autonomy must **decide** from an observation; it may not simply replay a fixed trace.
2. Difficulty is expressed as explicit, logged parameters (search budget, noise, information access).
3. A record-and-playback baseline is always available for comparison.
4. “Perfect play” claims are restricted to domains where a formal guarantee is possible; otherwise report win rates under documented constraints.
