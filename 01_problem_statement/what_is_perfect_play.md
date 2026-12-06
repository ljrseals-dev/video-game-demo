# What “Perfect Play” Means for This Title

“Perfect” is not a single concept. State clearly which definition applies to each game under study.

## 1. Tractable Discrete Games (Perfect Information)

**Definition:** The agent achieves the game-theoretic value of the starting position against any opponent (optimal play).

**Method:** Exhaustive or pruned search (minimax + alpha-beta, retrograde analysis, solvers).

**Examples:** Checkers (solved), Connect Four (solved), many small board games.

**What to report:** Proof of optimality or the exact value of the position.

## 2. Imperfect-Information Games

**Definition:** The agent converges to (or approximates) a Nash equilibrium — a strategy that cannot be exploited by any opponent.

**Method:** Game-theoretic algorithms combined with deep reinforcement learning (e.g. DeepNash on Stratego).

**What to report:** Exploitability metrics, convergence diagnostics, and head-to-head results against strong opponents.

## 3. Large Real-Time / Continuous Games

**Definition:** A near-optimal or superhuman policy under stated constraints (camera view, actions-per-minute limits, reaction time, etc.).

**Method:** Multi-agent reinforcement learning, search + learned evaluation, hybrid architectures (e.g. AlphaStar).

**What to report:** Win rates, Elo / ranking relative to human benchmarks, ablations under the same constraints used by human players.

## Repository Policy

- For any game where a formal proof is feasible, include the solver and the proof artifact.  
- For all other games, never claim “perfect play.” Claim “strong autonomous policy” and back it with quantitative results against humans or prior bots.  
- Always document the observation and action interfaces the agent actually uses.
