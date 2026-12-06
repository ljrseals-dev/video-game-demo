# Dynamic Difficulty Adjustment (DDA)

The agent adapts its strength in real time based on the human player’s performance.

## Examples from Production Games

- **Racing** (e.g. Sonic All-Stars Racing Transformed): catch-up mechanics and dynamic AI tailoring so the opponent stays competitive.
- **Halo “AI Director”**: monitors accuracy, deaths, and time in combat, then adjusts enemy spawns and aggression.

## Why MCTS is well-suited

MCTS can simulate different player responses and therefore can reason about how much to ease or tighten pressure.

## Research / Stakeholder Guidance

- DDA is impressive in live demos.
- It is harder to make fully reproducible.
- Recommended practice: always ship a **fixed All-Star bot** for benchmarking alongside any DDA mode used for player-facing demos.
- Log the DDA state transitions so experiments can be analyzed after the fact.
