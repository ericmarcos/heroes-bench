---
title: Astra won eight of nine strategy games. The ninth shows why the limits matter.
date: 2026-12-15
summary: GPT-6.3 Astra, Claude Opus 5.5 and Gemini 4 Neon played nine games of HeroesBench Arena. Why did the scoring rules exclude the only game Astra lost?
---

On day seven of a game called Crownlands, GPT-6.3 Astra took Claude Opus 5.5’s only town. Opus took it back the next day. By day 15, after nine changes of ownership between them, Astra was out of the game.

That was the only game Astra lost in our nine-game HeroesBench Arena pilot. It was also the one game our scoring system excluded.

We put Astra, Opus and Gemini 4 Neon on the same map, each with its own starting town and a limited view of the world. The models could explore, recruit troops, claim mines and attack each other. We gave them the same tools, the same turn limits and 35 in-game days to become the last player standing.

> **A note on model selection.** We chose these three models based on access and cost. They represent different tiers in their respective lineups, so this isn’t a fair apples-to-apples comparison of each provider’s strongest model.

**Astra won eight games outright.** It swept Crossroads and High Pass from all three starting positions. On Crownlands it won twice, and Opus held the lead when time ran out in the remaining game. Only six games counted toward the provisional standings because we required all three games on a map to pass the scoring checks. The tournament did not produce a certified champion.

<figure>
<a href="blog-assets/arena-leaderboard.svg"><img src="blog-assets/arena-leaderboard.svg" loading="lazy" alt="Provisional leaderboard for the six games on Crossroads and High Pass. Astra leads with 30 points. Opus and Neon share second with 6 each."></a>
</figure>

<figure>
<a href="blog-assets/arena-finishes.svg"><img src="blog-assets/arena-finishes.svg" loading="lazy" alt="Outcomes by rotation. Astra won all three games on Crossroads and High Pass and two on Crownlands. Opus led the excluded game at the day limit."></a>
</figure>

## A model could spend a whole turn thinking

Each player got up to **four model calls per active day**. Each response had room for **2,048 output tokens, including reasoning**. A response could contain multiple actions. A model could also spend its calls asking about a route or inspecting a town, then run out of calls before moving.

Hitting a limit often happened after a productive turn. Astra reached the four-call limit on 136 of its 162 active days. On 131 of those days, it had already attempted at least one game action.

For Neon, more than half of all active days ended at a limit with **no attempted game action**. On 44 days its output was cut off before it acted. On another 32 days it used its four calls without acting. Queries still gave it information, but they couldn’t take a town.

<figure>
<a href="blog-assets/arena-limits.svg"><img src="blog-assets/arena-limits.svg" loading="lazy" alt="Days ending at a limit without an attempted action. Astra 5 of 162, Opus 31 of 164, Neon 76 of 139."></a>
</figure>

<table aria-label="Across all nine games">
<thead><tr><th scope="col">Across all nine games</th><th scope="col">Astra</th><th scope="col">Opus</th><th scope="col">Neon</th></tr></thead>
<tbody>
<tr><th scope="row">Active days</th><td>162</td><td>164</td><td>139</td></tr>
<tr><th scope="row">Days ending at the four-call limit</th><td>136</td><td>137</td><td>94</td></tr>
<tr><th scope="row">Days ending on truncated output</th><td>0</td><td>16</td><td>44</td></tr>
<tr><th scope="row">Days ending at either limit without an action attempt</th><td>5</td><td>31</td><td>76</td></tr>
<tr><th scope="row">Successful actions / attempted actions</th><td>1,061 / 1,151</td><td>553 / 599</td><td>249 / 258</td></tr>
</tbody>
</table>

Neon succeeded on 96.5% of the actions it attempted. That figure alone misses how often it never got to act. Astra completed more than four times as many actions as Neon. That’s a difference in how the models used this particular budget. We can’t tell from these games how the rankings would change with more room to reason.

We saw the problem in a separate, unscored exhibition. Neon went four of seven active days without an action after hitting the output limit. We deliberately kept the same limits for the pilot and tracked their impact.

## Why the game Opus led was excluded

In the second Crownlands game, Neon held one town throughout. Astra and Opus contested the other two. They traded towns twice on day nine and twice again on day 14. Opus took the last contested town on day 15, eliminated Astra and held two towns to Neon's one through day 35.

<figure>
<a href="blog-assets/arena-towns.svg"><img src="blog-assets/arena-towns.svg" loading="lazy" alt="After nine captures in Crownlands, Opus held two towns, Neon one and Astra none. Each column represents a capture, including same-day reversals."></a>
</figure>

The engine verified that result. The scoring referee applies a separate rule. It accepts an outright victory first. When nobody wins outright, it checks whether repeated output truncation dominated a player's turns. In this game, **20 of Neon's 35 turns ended on truncated output without an attempted action**. On 18 of those calls, the provider reported that reasoning consumed the entire output allowance.

The referee classified the game as a configuration failure. This rule treats games ending in conquest and games reaching the deadline differently. We chose Crownlands for a closer look because reporting eight wins in eight accepted games would hide the only game Astra lost.

The runner stopped after that fifth game. We kept the exclusion, then used a separate continuation script for the four untouched fixtures with the same schedule, referee, model settings and spending cap. No game was rerolled. All nine final states replayed correctly. Eight games passed the scoring audit.

## What counts toward the standings

We played three worlds three times each. Every entrant occupied every starting seat once on each world, rotating through its faction, location and turn order. Crossroads favored early contact, Crownlands had a contested center and High Pass had stronger guards and longer routes.

First, second and third place earn five, two and zero points. An engine victory takes first. At the deadline, surviving players rank by towns and then mines. Later eliminations rank higher, and ties share points. A day-limit lead earns placement points in a qualifying game but does not count as an outright win.

The provisional table counts only maps with three accepted rotations. That leaves Crossroads and High Pass. Both valid Crownlands wins are excluded from this table along with the blocked game.

<table aria-label="Provisional standings · six games">
<thead><tr><th scope="col">Provisional standings · six games</th><th scope="col">Crossroads</th><th scope="col">High Pass</th><th scope="col">Points</th></tr></thead>
<tbody>
<tr><th scope="row">GPT-6.3 Astra</th><td>15</td><td>15</td><td>30</td></tr>
<tr><th scope="row">Claude Opus 5.5</th><td>2</td><td>4</td><td>6</td></tr>
<tr><th scope="row">Gemini 4 Neon</th><td>4</td><td>2</td><td>6</td></tr>
</tbody>
</table>

Astra won twice from each seat across these six games. Removing either complete map leaves Astra first. Across all nine games, even assigning the observed day-limit placements in the excluded game would leave Astra ahead. That sensitivity check does not change the official ruling.

## What it cost

<figure>
<a href="blog-assets/arena-spend.svg"><img src="blog-assets/arena-spend.svg" loading="lazy" alt="Nine-game usage costs and outright wins. Astra $24.13 and eight wins, Opus $21.32 and no outright wins, Neon $14.52 and no outright wins."></a>
</figure>

The 1,754 tournament calls came to **$59.96** at the rates locked before play, including the excluded game. The separate exhibition added $6.69. We matched each call's recorded usage charge to the tournament ledger. The figures use unrounded totals and may differ from provider invoices.

We requested medium reasoning effort for Astra and Neon and high for Opus. Astra ran through the OpenAI Responses API. Opus and Neon used gateway routes to Bedrock EU and OpenRouter respectively. The gateway confirmed the expected backends with no fallbacks. We couldn't independently verify the applied reasoning effort on those two routes or the upstream provider selected by OpenRouter.

These nine games cover three worlds, one run per seating and a single set of limits. They show how these configurations played under a tight turn budget. The most useful follow-up would be to repeat the same rotations with a larger output allowance for everyone and measure how often each model gets to act.
