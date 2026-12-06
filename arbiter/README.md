# ARBITER

Logic-driven autonomous game agents with tunable difficulty (Novice → All-Star).

This package implements the core of the video-game-demo research line:

- **Search-based** agents (PUCT MCTS with configurable strength)
- **TAPE** — record-and-playback baseline (non-autonomous)
- **Meta-equilibrium** / PSRO / Double Oracle machinery
- **UMBRA** — belief tracking over hidden opponent state
- **Difficulty tiers** as first-class, reproducible parameters
- **REDLINE** — red-team adversarial policy search (CEM)

## Install

```bash
cd arbiter
pip install -e .
# optional neural evaluators
pip install -e ".[torch]"
```

## Quick Demo

```bash
python -m arbiter.agents.mcts_agent --tier novice
python -m arbiter.agents.mcts_agent --tier all_star
python -m arbiter.agents.record_playback   # TAPE baseline
```

## Package Layout

```
arbiter/
├── env/           # GameEnv protocol, toy duel, pixel adapter
├── search/        # Evaluators + PUCT MCTS
├── agents/        # Random, TAPE, MCTS (tiered), REDLINE, ARBITER
├── equilibrium/   # Fictitious play, PSRO, Double Oracle
├── belief/        # UMBRA Bayesian filter
├── difficulty/    # Novice / Hard / Expert / All-Star parameter maps
├── train/         # Self-play + CEM red-team
└── eval/          # Head-to-head + reporting
```

## Design Principles

1. Every agent that claims autonomy must **decide** from an observation; it may not simply replay a fixed trace.
2. Difficulty is expressed as explicit, logged parameters (search budget, noise, information access).
3. A TAPE (record-and-playback) baseline is always available for comparison.
4. “Perfect play” claims are restricted to domains where a formal guarantee is possible; otherwise report win rates under documented constraints.
