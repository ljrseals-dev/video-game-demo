# Game Description

> Replace this file with a precise description of the target game(s) for which ARBITER agents are being developed.

## Required Sections

1. **Genre & Core Loop**  
   What kind of game is this? (turn-based, real-time strategy, shooter, platformer, racing, fighting, etc.)

2. **State Representation**  
   - Fully observable or partially observable?  
   - Discrete or continuous state space?  
   - Approximate size of the state space (or why it is intractable).

3. **Action Space**  
   - Discrete, continuous, or hybrid?  
   - Typical actions per second / actions per minute constraints.  
   - Human-like constraints (camera control, limited simultaneous actions, etc.).

4. **Information Structure**  
   - Perfect information?  
   - Hidden information / fog of war / private cards?  
   - Stochastic elements (dice, random spawns, physics noise)?

5. **Win / Reward Conditions**  
   - Zero-sum?  
   - Cooperative?  
   - Multi-objective?

6. **Human Benchmarks**  
   - Existing skill tiers or ranking systems.  
   - Any published AI or bot results that can serve as reference points.

## Notes for ARBITER

- If the game is small and discrete, a search-based solver with proven optimality is realistic.  
- If the game is large / continuous / imperfect-information, focus on strong policies measured by win rate under human-like constraints.  
- Always document the observation interface the agent actually receives (pixels only, memory reads, API state, etc.).
