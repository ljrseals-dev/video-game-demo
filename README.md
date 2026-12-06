# ARBITER

**Autonomous Logic-Driven Game Agents**  
Research repository & stakeholder demo for mathematical / learned agents that play video games without human input, with tunable difficulty tiers (Novice → Hard → Expert → All-Star).

---

## Short Answer

You are **not** limited to record-and-playback. For many games you can build a mathematical or logic-driven autonomous agent that plays without human input — and you can tune it across difficulty tiers. The key is choosing the right approach for your game’s state space, and being honest about what “perfect” actually means for your title.

---

## Repository Structure

```
README.md
├── 01_problem_statement/
│   ├── game_description.md
│   ├── what_is_perfect_play.md
│   └── difficulty_tiers.md
├── 02_approaches/
│   ├── record_and_playback/       # baseline: scripted demo
│   ├── search_based/              # minimax, MCTS, hybrid
│   ├── reinforcement_learning/    # self-play, policy gradient, DQN
│   └── hybrid/                    # search + learned evaluation
├── 03_difficulty_scaling/
│   ├── parameterized_search/
│   ├── dynamic_difficulty/
│   └── behavioral_stylization/
├── 04_experiments/
│   ├── benchmark_results.csv
│   ├── human_evaluation.md
│   └── reproducibility.md
├── 05_demo/
│   ├── run_all_star.py
│   ├── run_novice.py
│   └── record_replay_baseline.py
├── 06_references/
│   └── annotated_bibliography.md
└── docs/
    └── Arbiter_Autonomous_Game_Demo.pptx   # Stakeholder briefing deck
└── brute_genius/                          # Full Python package
    ├── pyproject.toml
    ├── brute_genius/                      # env, search, agents, equilibrium, …
    ├── experiments/
    └── tests/
```

---

## Quick Start (Demo)

```bash
# High-level stubs
python 05_demo/run_novice.py
python 05_demo/run_all_star.py
python 05_demo/record_replay_baseline.py

# Full implementation package (brute_genius)
cd brute_genius
pip install -e .
python -m brute_genius.agents.mcts_agent --tier novice
python -m brute_genius.agents.mcts_agent --tier all_star
python -m brute_genius.agents.record_playback
pytest tests/ -q
```

---

## Core Claims

1. **Two fundamentally different demos**  
   - Record-and-playback = fixed input trace (brittle, not deciding).  
   - Logic-driven agent = observes state/pixels and selects actions in real time.

2. **“Perfect play” is context-dependent**  
   - Tractable discrete games → provable optimality (minimax / solvers).  
   - Imperfect-information games → Nash equilibrium (e.g. DeepNash).  
   - Large real-time games → strong learned policy measured by win rate / human benchmarks (e.g. AlphaStar).

3. **Difficulty is a first-class design problem**  
   - Parameterized search strength (depth, rollouts, noise).  
   - Dynamic difficulty adjustment (DDA).  
   - Behavioral stylization (human-like weaknesses / skill-matched policies).

4. **Baseline comparison is mandatory**  
   Always include a record-and-playback agent so stakeholders can see the difference between “replaying a tape” and “actually thinking.”

---

## Honest Caveat

You cannot mathematically guarantee perfect play for every video game. Perfect play is only tractable when the state space is finite and small enough (or has a computable equilibrium). For large action games the realistic claim is **superhuman-level autonomous play** measured by win rate against human benchmarks — not a formal proof of optimality.

That is the correct scientific framing and should be stated clearly in every research artifact.

---

## License

Research prototype. See individual approach folders for any third-party code licenses.
