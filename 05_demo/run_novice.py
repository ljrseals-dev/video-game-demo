#!/usr/bin/env python3
"""
ARBITER Demo — Novice tier

Shallow search, high execution noise, limited action set.
Replace the placeholder logic with the real agent interface for your game.
"""

import time
import random

def main():
    print("=" * 60)
    print("ARBITER // ARBITER-N (NOVICE)")
    print("Shallow search · High noise · Limited actions")
    print("=" * 60)

    # Placeholder loop — replace with real game interface
    for step in range(10):
        # Simulate a weak decision
        action = random.choice(["move_left", "move_right", "jump", "wait"])
        noise = random.uniform(-6.0, 6.0)  # ~6° aiming / execution error
        print(f"[step {step:02d}] action={action:12s}  noise={noise:+.1f}°")
        time.sleep(0.15)

    print("\nNovice demo finished. Swap this stub for your real agent runner.")

if __name__ == "__main__":
    main()
