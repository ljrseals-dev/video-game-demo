"""Deterministic, fully cloneable 2-player toy game for unit tests and demos.

Rules (simplified duel):
  - Two players alternate turns.
  - Each has HP starting at 10.
  - Actions: 0=Attack (deal 2 dmg), 1=Heavy (deal 4, but costs 1 self), 2=Defend (block next 2 dmg).
  - First to 0 HP loses. Draw if both reach 0 on the same turn (rare).
"""

from __future__ import annotations

import copy
from typing import Sequence

import numpy as np

from brute_genius.env.interface import EnvSpec, GameEnv, StepResult


class ToyDuelEnv:
    """Simple deterministic 2p environment that supports exact cloning."""

    def __init__(self, max_hp: int = 10, max_steps: int = 40):
        self.max_hp = max_hp
        self.spec = EnvSpec(
            name="toy_duel",
            n_players=2,
            action_space_size=3,
            observation_shape=(6,),  # [my_hp, opp_hp, my_def, opp_def, turn, steps]
            is_deterministic=True,
            is_perfect_info=True,
            max_episode_steps=max_steps,
        )
        self._hp = [max_hp, max_hp]
        self._def = [0, 0]          # remaining defence points
        self._turn = 0
        self._steps = 0
        self._done = False
        self._outcome: Sequence[float] | None = None

    # ------------------------------------------------------------------
    # GameEnv protocol
    # ------------------------------------------------------------------
    def reset(self, seed: int | None = None) -> np.ndarray:
        self._hp = [self.max_hp, self.max_hp]
        self._def = [0, 0]
        self._turn = 0
        self._steps = 0
        self._done = False
        self._outcome = None
        return self._obs()

    def step(self, action: int) -> StepResult:
        if self._done:
            raise RuntimeError("Episode already finished")
        if action not in self.legal_actions():
            raise ValueError(f"Illegal action {action}")

        me = self._turn
        opp = 1 - me

        # Clear previous defence for the acting player at start of their turn
        # (defence only lasts one incoming attack window)
        dmg = 0
        if action == 0:          # Attack
            dmg = 2
        elif action == 1:        # Heavy
            dmg = 4
            self._hp[me] = max(0, self._hp[me] - 1)
        elif action == 2:        # Defend
            self._def[me] = 2

        if dmg > 0:
            blocked = min(self._def[opp], dmg)
            self._def[opp] -= blocked
            self._hp[opp] = max(0, self._hp[opp] - (dmg - blocked))

        self._steps += 1
        self._turn = opp

        # Terminal check
        if self._hp[0] <= 0 or self._hp[1] <= 0 or self._steps >= self.spec.max_episode_steps:
            self._done = True
            if self._hp[0] <= 0 and self._hp[1] <= 0:
                self._outcome = [0.0, 0.0]
            elif self._hp[0] <= 0:
                self._outcome = [-1.0, 1.0]
            elif self._hp[1] <= 0:
                self._outcome = [1.0, -1.0]
            else:
                # timeout → draw
                self._outcome = [0.0, 0.0]

        reward = 0.0
        if self._done and self._outcome is not None:
            # Reward from the perspective of the player who just acted
            reward = float(self._outcome[me])

        return StepResult(
            observation=self._obs(),
            reward=reward,
            done=self._done,
            info={"hp": list(self._hp), "def": list(self._def)},
            rewards=list(self._outcome) if self._done else None,
        )

    def legal_actions(self) -> Sequence[int]:
        if self._done:
            return []
        return [0, 1, 2]

    def current_player(self) -> int:
        return self._turn

    def clone(self) -> "ToyDuelEnv":
        return copy.deepcopy(self)

    def is_terminal(self) -> bool:
        return self._done

    def outcome(self) -> Sequence[float] | None:
        return self._outcome

    # ------------------------------------------------------------------
    def _obs(self) -> np.ndarray:
        me = self._turn
        opp = 1 - me
        return np.array(
            [
                self._hp[me] / self.max_hp,
                self._hp[opp] / self.max_hp,
                self._def[me] / 2.0,
                self._def[opp] / 2.0,
                float(me),
                self._steps / self.spec.max_episode_steps,
            ],
            dtype=np.float32,
        )
