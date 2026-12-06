# video-game-demo — ARBITER

**Autonomous Logic-Driven Game Agents**  
Research repository & stakeholder demo for mathematical / learned agents that play video games without human input, with tunable difficulty tiers (Novice → Hard → Expert → All-Star).

---

## Short Answer

You are **not** limited to record-and-playback (TAPE). For many games you can build a mathematical or logic-driven autonomous agent that plays without human input — and you can tune it across difficulty tiers. The key is choosing the right approach for your game’s state space, and being honest about what “perfect” actually means for your title.

---

## Repository Structure

```
video-game-demo/
├── README.md
├── LICENSE
├── .gitignore
├── Makefile                          # one-command demo + bench
│
├── 01_problem_statement/
│   ├── game_description.md
│   ├── what_is_perfect_play.md
│   └── difficulty_tiers.md
│
├── 02_approaches/
│   ├── record_and_playback/          # TAPE baseline
│   ├── search_based/                 # ARBITER core: MCTS / minimax / hybrid
│   ├── reinforcement_learning/
│   └── hybrid/
│
├── 03_difficulty_scaling/
│   ├── parameterized_search/
│   ├── dynamic_difficulty/
│   └── behavioral_stylization/
│
├── 04_experiments/
│   ├── benchmark_results.csv
│   ├── human_evaluation.md
│   ├── reproducibility.md
│   └── runs/                         # generated artifacts (gitignored)
│
├── 05_demo/
│   ├── run_novice.py                 # ARBITER-N
│   ├── run_all_star.py               # ARBITER★
│   └── record_replay_baseline.py     # TAPE
│
├── 06_references/
│   └── annotated_bibliography.md
│
├── docs/
│   └── Arbiter_Autonomous_Game_Demo.pptx
│
└── arbiter/                          # installable Python package
    ├── pyproject.toml
    ├── arbiter/
    │   ├── env/ · search/ · agents/ · equilibrium/
    │   ├── belief/ · difficulty/ · train/ · eval/
    ├── experiments/
    └── tests/
```

---

## Quick Start

```bash
# One-command demos
make demo-novice
make demo-allstar
make demo-tape
make test
make bench

# Or manually
cd arbiter && pip install -e .
python -m arbiter.agents.mcts_agent --tier all_star
python -m arbiter.agents.record_playback
pytest arbiter/tests/ -q
```

---

## Core Claims

1. **Two fundamentally different demos**  
   - **TAPE** (record-and-playback) = fixed input trace (brittle, not deciding).  
   - **ARBITER** = observes state/pixels and selects actions in real time.

2. **“Perfect play” is context-dependent**  
   - Tractable discrete games → provable optimality (minimax / solvers).  
   - Imperfect-information games → Nash equilibrium (e.g. DeepNash).  
   - Large real-time games → strong learned policy measured by win rate / human benchmarks.

3. **Difficulty is a first-class design problem**  
   - Parameterized search strength (depth, rollouts, noise).  
   - Dynamic difficulty adjustment (DDA).  
   - Behavioral stylization (human-like weaknesses / skill-matched policies).

4. **Baseline comparison is mandatory**  
   Always include a TAPE agent so stakeholders can see the difference between “replaying a tape” and “actually thinking.”

---

## Honest Caveat

You cannot mathematically guarantee perfect play for every video game. Perfect play is only tractable when the state space is finite and small enough (or has a computable equilibrium). For large action games the realistic claim is **superhuman-level autonomous play** measured by win rate against human benchmarks — not a formal proof of optimality.

That is the correct scientific framing and should be stated clearly in every research artifact.

---

## License

MIT — see [LICENSE](LICENSE).
