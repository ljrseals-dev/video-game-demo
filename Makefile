.PHONY: install test demo-novice demo-allstar demo-tape bench clean

install:
	cd arbiter && pip install -e ".[dev]"

test:
	cd arbiter && python -m pytest tests/ -q

demo-novice:
	cd arbiter && python -m arbiter.agents.mcts_agent --tier novice

demo-allstar:
	cd arbiter && python -m arbiter.agents.mcts_agent --tier all_star

demo-tape:
	cd arbiter && python -m arbiter.agents.record_playback

bench:
	cd arbiter && python -c "\
from arbiter.env.toy_duel import ToyDuelEnv; \
from arbiter.agents.mcts_agent import MCTSAgent; \
from arbiter.agents.record_playback import RecordPlaybackAgent; \
from arbiter.eval.head_to_head import evaluate; \
from arbiter.eval.report import print_h2h; \
env_fn = ToyDuelEnv; \
a = MCTSAgent(tier='expert', action_space_size=3); \
b = RecordPlaybackAgent(); \
r = evaluate(env_fn, a, b, n_games=20); \
print_h2h(r, 'ARBITER-Expert', 'TAPE')"

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name '*.egg-info' -exec rm -rf {} + 2>/dev/null || true
	rm -rf 04_experiments/runs/*
