# Graded development pilot

[pilot.csv](pilot.csv) contains one row per objective and model. All 24 rows represent distinct episodes, with one attempt per pair. The objectives share worlds, so rows are not independent samples of new environments.

| Field | Meaning |
| --- | --- |
| objective | Plain-language name of the quantity or goal |
| model | Reported model under the pilot settings |
| value | Nonnegative integer outcome before normalization |
| unit | Gold on hand, tiles revealed, mines held, victories, elapsed game days or counted actions |
| better | Direction of improvement within this objective, higher or lower |
| scenario_success | Whether the required scenario goal was met |
| replay_verified | Whether replay confirmed the recorded result |

Both flags use lowercase true or false. This reviewed sample has only verified successes. The validator rejects other records. See [scoring and limitations](../research/method.md) before comparing outcomes.

## Matched frontier study

[frontier.csv](frontier.csv) is a separate six-row dataset. Each model column holds one replay-verified observation per objective. For graded rows, the deadline field is blank, the unit identifies the raw measure and better specifies its direction. Gold is cash at the end of day 21. Construction counts attempted game actions, including rejections and excluding waiting. For deadline rows, the value is the finishing day or “miss” if the objective was incomplete by the inclusive day limit. Dropped repeats have no observations. The site build generates the opening chart from this file.
