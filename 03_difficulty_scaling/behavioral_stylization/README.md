# Behavioral Stylization

Make the AI behave like a human of a given skill level rather than simply searching less.

## Techniques

- Inject reaction-time delays
- Limit the available action set
- Add aiming jitter / execution noise
- Train separate policies at beginner, intermediate, and expert skill levels
- Use a classifier to match the AI’s skill tier to the observed player

## Reported Results

Recent frameworks have demonstrated >97 % accuracy in categorizing player skill and selecting a matching AI policy. This produces difficulty that feels natural instead of artificially handicapped.

## When to Prefer Stylization

- Player-facing modes where “fun” and perceived fairness matter more than pure strength ranking.
- Games in which pure search-budget reduction produces unnatural or robotic behavior.
