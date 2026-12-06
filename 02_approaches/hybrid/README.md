# Hybrid Agents (Search + Learned Evaluation)

Combine the strengths of search and learning.

## Typical Pattern

- A neural network (or other learned model) supplies a strong evaluation function or policy prior.
- A search algorithm (MCTS, minimax, etc.) uses that evaluation / prior at the leaves or as a guide.
- At inference time the search budget becomes the primary difficulty knob.

## Advantages

- Better sample efficiency than pure RL in many domains.
- Interpretable difficulty scaling via search limits.
- Can still claim mathematical structure (the search algorithm) while benefiting from learned knowledge.

## Documentation

Record both the network checkpoint and the exact search parameters used for every reported result.
