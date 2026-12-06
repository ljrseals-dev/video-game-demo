# Reproducibility

Every published result must be reproducible from the contents of this repository plus publicly available dependencies.

## Required Artifacts

- Exact random seeds (or seed ranges) used for training and evaluation.
- Hardware description (CPU/GPU model, memory, OS).
- Hyperparameter tables or configuration files for every agent tier.
- Model checkpoints (or clear instructions to regenerate them).
- Environment / game version and any patches applied.
- Observation and action interface specification.

## Recommended Practice

- Prefer fixed “All-Star” configurations for benchmarking over pure DDA runs.
- Log full configuration dictionaries alongside every experimental run.
- Prefer containerized environments (Docker / singularity) when the game engine allows it.
