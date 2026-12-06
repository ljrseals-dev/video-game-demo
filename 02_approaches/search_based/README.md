# Search-Based Agents

Classical and hybrid search methods that plan over a game tree or Monte-Carlo tree.

## Core Techniques

- **Minimax + Alpha-Beta pruning** — exact for perfect-information, zero-sum games of modest branching factor.
- **Monte-Carlo Tree Search (MCTS)** — scales better to larger trees; naturally supports asymmetric time budgets.
- **Hybrid Minimax–MCTS** — combine exact search at the root with Monte-Carlo rollouts deeper in the tree.
- **Evaluation functions** — hand-crafted or learned; noise can be injected for difficulty scaling.

## Difficulty Control

Vary at runtime:

- Search depth / time budget
- Number of rollouts / simulations
- Exploration constant (UCT / PUCT)
- Evaluation-function noise
- Access to information (e.g., ignore wind, fog, or certain mechanics for weaker tiers)

This is the cleanest, most reproducible way to realize Novice / Hard / Expert / All-Star tiers.

## References in this repo

See `03_difficulty_scaling/parameterized_search/` for concrete parameter schedules.
