#!/usr/bin/env python3
"""
ARBITER Demo — Record-and-Playback Baseline

Replays a fixed input trace. Useful for regression / cinematic demos
and as the “dumb” baseline that logic-driven agents must outperform.
"""

import time

# Example fixed trace (replace with real recorded inputs)
TRACE = [
    "move_right",
    "move_right",
    "jump",
    "move_left",
    "attack",
    "move_right",
    "wait",
    "jump",
    "attack",
    "move_left",
]

def main():
    print("=" * 60)
    print("ARBITER // RECORD-AND-PLAYBACK BASELINE")
    print("Fixed input trace — not deciding, only replaying")
    print("=" * 60)

    for step, action in enumerate(TRACE):
        print(f"[step {step:02d}] replaying action={action}")
        time.sleep(0.12)

    print("\nBaseline finished. Compare against run_novice.py / run_all_star.py")
    print("to demonstrate that the logic-driven agents are actually thinking.")

if __name__ == "__main__":
    main()
