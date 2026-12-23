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

## Battle transfer study

[transfer.csv](transfer.csv) holds 104 rows, one per test, opponent and policy. No language models took part. Each test uses 240 starting positions played from both sides. The same positions are used for every policy, so rows are not independent.

| Field | Meaning |
| --- | --- |
| test | `vcmi` and `same_battles` use the same 240 battles in VCMI and in our engine. `new_worlds` uses newly generated worlds. `reference_rules` uses a fixed rule set modeled on Heroes III |
| opponent | `built_in_ai` is the battle AI of the engine being used. `starting_policy` is the policy before training |
| training | `none`, `broad` (a new generated world for every battle), `narrow` (one generated world) or `reverse` (in VCMI) |
| run | `start` for the policy before training, `1` to `3` for training runs, `all` for the three together |
| battles | Battles played |
| points | One per win, half per draw. A battle stopped at the limit of 1,500 decisions scores zero |
| change_low, change_high | 95% interval for the change in win rate from the starting policy, in percentage points |

The intervals are bootstraps over starting positions. They leave out the variation between training runs. The primary comparison, fixed before training, is `vcmi`, `built_in_ai`, `broad`, `all`. The others are secondary.
