#!/usr/bin/env python3
"""Regenerate benchmark_results.csv: each tier vs the playback baseline, sides swapped."""
import csv
import random
import sys
from pathlib import Path

import numpy as np

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "arbiter"))
from arbiter.agents.mcts_agent import MCTSAgent
from arbiter.agents.record_playback import RecordPlaybackAgent
from arbiter.env.toy_duel import ToyDuelEnv
from arbiter.eval.head_to_head import evaluate

SEED = 0
rows = []
for tier, games in [("novice", 100), ("hard", 100), ("expert", 40), ("all_star", 20)]:
    random.seed(SEED)
    np.random.seed(SEED)
    r = evaluate(ToyDuelEnv, MCTSAgent(tier), RecordPlaybackAgent(), n_games=games)
    rows.append([tier, "record_playback", games, r["agent_a_wins"], r["agent_b_wins"],
                 r["draws"], round(r["agent_a_win_rate"], 3), SEED])
with open(here / "benchmark_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow("tier opponent games wins losses draws win_rate seed".split())
    w.writerows(rows)
