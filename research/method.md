# What changes when the objective changes?

A procedural generator creates unfamiliar worlds. The agent observes a limited view and uses tools to gather information and act over successive days. A choice can consume resources needed many turns later. Reusing the same world under different incentives lets us compare strategies while holding geography fixed.

The graded study used single-player worlds without active opponents, automatic combat, fresh context for each episode and a common medium reasoning setting. Each model played each objective once across two development seeds. The project checked the recorded actions against the regenerated environment. A confirmed outcome can be a failure. Verification establishes consistency with the environment, without establishing optimal play.

## Hypotheses about planning

Heroes-Bench uses an independent engine inspired by Heroes of Might and Magic III. Procedurally generated factions vary the available buildings, creatures and dependencies. Generated worlds vary access to resources. This lets us treat the game as a toy model of planning with incomplete information.

A shorter deadline should reduce the appeal of slow investments. An expensive detour should increase the value of scouting before committing. An adaptive rival could change the timing of both decisions, a hypothesis for future opponent studies. To establish predictive value beyond games, we would need to compare these behaviors with independent measures of scheduling or budgeting on unfamiliar problems.

## Reading the eight quantities

The four higher-is-better rows measure the end of day 21. Survival qualified the run for scoring. Gold means cash after any sales. Exploration counts revealed tiles. Mines count sites still held. Victories count battles won.

The lower-is-better rows measure the day of controlling all towns, actions to complete a top dwelling, victories by the time all towns were held, and the day a hero reached level seven. Action counts include rejected game actions and choices. Waiting and information queries are free. The victories measure leaves losses unpenalized and is under revision.

Offline grading gave zero for a missed goal. Otherwise a linear scale awarded zero at a baseline and 100 at a fixed reference, with a floor of zero and no upper cap. The pilot averaged the eight scores equally. A weak reference lets a single task overwhelm that average. Gold and battles won together explain approximately 75% of the Astra–Terra mean gap. The public table preserves the original units. The CSV alone cannot reconstruct normalized scores or establish replay validity.

## Next tests

Repeat attempts to measure variation, compare interfaces and check that stronger references leave room for improvement. Separate fresh holdouts from development worlds. Require an on-time verified solution before treating a deadline as a scoring standard. The [battle transfer study](experiments.md) found a gain in one other game engine for a small trained policy. These results do not establish transfer outside games.

## Exploratory frontier score

The matched study protocol reported the two groups separately and specified no combined ranking. This descriptive index was developed after observing the outcomes. Scoring relative to the strongest observed run would give Astra 100. We chose fixed targets to leave room for improvement and keep a model’s score stable when peers change.

| Measure | Full credit | Evidence |
| --- | --- | --- |
| Gold | 125,000 | About 6% beyond 117,546, unverified |
| Town capture | Day 4 | One day faster than day 5, unverified |
| Construction | 14 actions | Achieved in a replay-verified run |

Give each task equal weight. Each deadline earns 100 for an on-time finish and zero for a miss. For optimization multiply gold divided by its target, or the day or action target divided by the observed value, by 100. Cap each at 100 and average before rounding. Unplayed repeats are excluded.

The targets are judgment calls. With the three best observed quantities as references, the same data would score Astra 100.0, Opus 82.2 and Neon 69.7. With the stretch targets they score 95.7, 79.7 and 67.0. No run shows that either stretch target is attainable. A future confirmatory study should verify feasibility and fix the scale before testing on fresh worlds.

Reproduce the scores with `python3 -B analysis/frontier.py` from the repository root.
