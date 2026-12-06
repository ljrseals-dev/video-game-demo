# Parameterized Search Strength

The most transparent and reproducible difficulty mechanism.

## Principle

Keep the **same** planner / algorithm. Only change its computational budget or information access.

## Concrete Knobs

| Parameter              | Effect on Strength                          |
|------------------------|---------------------------------------------|
| Search depth           | Deeper = stronger                           |
| Number of simulations  | More rollouts = stronger                    |
| Exploration constant   | Affects breadth vs. depth trade-off         |
| Evaluation noise       | Higher noise = weaker / more human-like     |
| Information masking    | Hide wind, fog, or other mechanics for weak tiers |
| Action set restriction | Limit available moves for novice            |

## Example (illustrative)

- **Novice**: ~900 simulations, high aiming error (~6°), ignores wind  
- **Hard**: ~3 000 simulations, small noise, full mechanics  
- **Expert**: ~6 000+ simulations, no execution noise, strong eval  
- **All-Star**: maximum budget or converged trained policy, DDA off

Exact numbers must be calibrated for the target game and published in experiment logs.
