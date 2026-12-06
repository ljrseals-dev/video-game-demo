# Reinforcement Learning Agents

Learned policies that map observations (state or pixels) to actions.

## Common Families

- **Value-based** — DQN and variants.
- **Policy gradient / Actor-Critic** — PPO, A2C, SAC, etc.
- **Self-play / Multi-agent RL** — essential for competitive zero-sum settings (AlphaStar-style).
- **Model-free + game theory** — approaches that target Nash equilibria in imperfect-information games (DeepNash).

## Observation Interfaces

Document clearly whether the agent receives:

- Engine state / API
- Memory reads
- Raw pixels only (end-to-end neural controller)

Pixel-only agents are especially persuasive for stakeholder demos because they cannot be accused of “cheating” via privileged state.

## Difficulty

- Train separate policies at different skill levels, or
- Add behavioral noise / action masking / reaction delays at inference time, or
- Use a skill classifier to select among trained policies.
