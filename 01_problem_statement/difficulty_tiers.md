# Difficulty Tiers: Novice → Hard → Expert → All-Star

Difficulty scaling is a first-class design problem, not an afterthought.

## Recommended Mapping

| Tier       | Search Budget          | Execution Noise      | Information Access          | Behavioral Notes                     |
|------------|------------------------|----------------------|-----------------------------|--------------------------------------|
| **Novice** | Shallow (few simulations / low depth) | High (aiming error, reaction delay) | Limited or ignores some mechanics | Restricted action set                |
| **Hard**   | Moderate               | Small                | Full mechanics              | Competitive but beatable             |
| **Expert** | Deep                   | None                 | Full + strong evaluation    | Near-optimal under constraints       |
| **All-Star** | Maximum / converged policy | None              | Full strength               | DDA disabled; benchmark reference    |

## Implementation Families

### A. Parameterized Search Strength (preferred for reproducibility)
Keep the same planner; vary depth, number of rollouts, exploration constant, evaluation-function noise, or access to information. Explicit and easy to document.

### B. Dynamic Difficulty Adjustment (DDA)
Agent monitors player performance (accuracy, deaths, time in combat, race position) and adapts in real time. Impressive for player-facing demos; harder to reproduce exactly. Offer both a fixed All-Star bot and a DDA mode.

### C. Behavioral Stylization
Instead of (or in addition to) reducing search power, inject human-like weaknesses or train separate policies at different skill levels. Modern frameworks report high accuracy in matching AI skill to player skill via classifiers.

## Documentation Requirement

Every published result must state which tier was used and the exact parameter values (or policy checkpoint) that produced it.
