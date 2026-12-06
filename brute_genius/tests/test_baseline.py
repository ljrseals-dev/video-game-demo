"""Record-and-playback baseline must not be autonomous."""

from brute_genius.agents.record_playback import RecordPlaybackAgent
from brute_genius.env.toy_duel import ToyDuelEnv


def test_playback_follows_trace():
    trace = [0, 1, 2, 0, 1]
    agent = RecordPlaybackAgent(trace=trace)
    env = ToyDuelEnv()
    env.reset()
    agent.reset()

    for expected in trace:
        action = agent.select_action(env)
        assert action == expected
        # Advance the environment so the next call is meaningful
        if not env.is_terminal():
            env.step(action)


def test_playback_is_deterministic():
    agent = RecordPlaybackAgent(trace=[0, 0, 0])
    env = ToyDuelEnv()
    env.reset()
    agent.reset()
    a1 = [agent.select_action(env) for _ in range(3)]
    agent.reset()
    a2 = [agent.select_action(env) for _ in range(3)]
    assert a1 == a2
