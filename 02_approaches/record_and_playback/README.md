# Record-and-Playback (Baseline)

## What it is

A scripted / imitation baseline. A developer (or an expert player) records a sequence of inputs; the game later replays those inputs.

## Characteristics

- Deterministic (given the same initial state and no physics drift).
- Brittle: any divergence in game state breaks the replay.
- Some production systems record inputs rather than absolute positions and apply soft-sync correction, but the agent is still not deciding anything — it is following a fixed trace.

## When it is useful

- Regression testing.
- Cinematic / marketing demos where a specific sequence must be shown.
- Baseline against which true autonomous agents are compared.

## What it is not

It is **not** an autonomous playing agent. Stakeholders should never be left with the impression that a replay constitutes “the AI playing the game.”

## Implementation Notes

Place recorded traces, a replay runner, and any soft-sync logic in this folder. The demo script `05_demo/record_replay_baseline.py` should invoke the code here.
