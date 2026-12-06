"""Record-and-playback agent — the NON-autonomous baseline.

This agent does not decide anything. It simply replays a fixed sequence of
actions. It exists so that every research claim can be compared against a
clearly non-thinking baseline.
"""

from __future__ import annotations

from typing import Sequence

import numpy as np

from brute_genius.env.interface import GameEnv


class RecordPlaybackAgent:
    """
    Replays a pre-recorded action trace.

    Parameters
    ----------
    trace : sequence of ints
        Fixed list of actions. When exhausted, falls back to action 0
        (or the first legal action) so the episode can still terminate.
    """

    def __init__(self, trace: Sequence[int] | None = None):
        self.trace = list(trace) if trace is not None else [0, 0, 1, 2, 0, 1, 0, 2, 1, 0]
        self._idx = 0

    def select_action(self, env: GameEnv, observation: np.ndarray | None = None) -> int:
        legal = list(env.legal_actions())
        if not legal:
            raise RuntimeError("No legal actions")
        if self._idx < len(self.trace):
            a = self.trace[self._idx]
            self._idx += 1
            if a in legal:
                return a
        # Fallback once the trace is exhausted or the recorded action is illegal
        return legal[0]

    def reset(self) -> None:
        self._idx = 0


def main():
    from brute_genius.env.toy_duel import ToyDuelEnv

    env = ToyDuelEnv()
    agent = RecordPlaybackAgent()
    obs = env.reset()
    agent.reset()
    print("ARBITER // RECORD-AND-PLAYBACK BASELINE")
    print("Replaying fixed trace — not deciding.\n")
    step = 0
    while not env.is_terminal():
        action = agent.select_action(env, obs)
        result = env.step(action)
        print(f"step {step:02d}  action={action}  reward={result.reward:.1f}  done={result.done}")
        obs = result.observation
        step += 1
        if step > 30:
            break
    print("\nBaseline finished. Compare against MCTS / BruteGenius agents.")


if __name__ == "__main__":
    main()
