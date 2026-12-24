#!/usr/bin/env python3
"""Run the record-and-playback baseline on ToyDuel."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "arbiter"))
from arbiter.agents.record_playback import main

main()
