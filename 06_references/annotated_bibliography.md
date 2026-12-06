# Annotated Bibliography

## Foundational Search & Game Theory

- **Minimax / Alpha-Beta** — Classic exact methods for perfect-information zero-sum games. Still the gold standard when the state space is small enough.
- **Monte-Carlo Tree Search (MCTS)** — Primary practical search method for larger trees; supports natural difficulty scaling via simulation budget.
- **Hybrid Minimax–MCTS for General Game Playing** — Explicitly frames difficulty adjustment as regulating algorithm strength at runtime by varying search limits and evaluation depth.

## Landmark Learning Results

- **DeepNash (DeepMind)** — Combined model-free deep RL with game theory to reach a Nash equilibrium in Stratego (imperfect information). Demonstrates a mathematical notion of “perfect” for hidden-information games.
- **AlphaStar (DeepMind)** — Grandmaster-level StarCraft II under human-like constraints (camera, limited APM). Shows what “strong policy” looks like for large real-time games.

## Difficulty & Human-like Agents

- Production examples: Halo AI Director, racing catch-up systems (Sonic All-Stars Racing Transformed and similar).
- Recent skill-matching frameworks that train agents at multiple skill levels and classify player skill (>97 % reported accuracy) for natural difficulty tiers.

## Open Research Codebases (organizational models)

- **MicroRTS** — Clean separation of mcts/, minimax/, and RL agents; good template for repository layout.
- **Generals.io RL work** — Modular RTS benchmark with documented code and tutorials.

## Internal Principle

Always distinguish:

1. Games for which optimality can be **proven**.
2. Games for which a strong policy can be **demonstrated** via win rates and human benchmarks.

Both are legitimate research outcomes when framed correctly.
