"""Simple text reporting for evaluation results."""

from __future__ import annotations

from typing import Any


def format_h2h(result: dict[str, Any], name_a: str = "Agent A", name_b: str = "Agent B") -> str:
    lines = [
        "=" * 50,
        f"Head-to-Head: {name_a} vs {name_b}",
        "=" * 50,
        f"Games played : {result['n_games']}",
        f"{name_a} wins : {result['agent_a_wins']}  ({result['agent_a_win_rate']:.1%})",
        f"{name_b} wins : {result['agent_b_wins']}",
        f"Draws        : {result['draws']}",
        f"Avg steps    : {result['avg_steps']:.1f}",
        "=" * 50,
    ]
    return "\n".join(lines)


def print_h2h(result: dict[str, Any], name_a: str = "Agent A", name_b: str = "Agent B") -> None:
    print(format_h2h(result, name_a, name_b))
