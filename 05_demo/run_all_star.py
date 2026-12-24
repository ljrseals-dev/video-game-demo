#!/usr/bin/env python3
"""Run the real all_star-tier MCTS agent on ToyDuel (it plays both sides)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "arbiter"))
from arbiter.agents.mcts_agent import main

sys.argv = [sys.argv[0], "--tier", "all_star"]
main()
