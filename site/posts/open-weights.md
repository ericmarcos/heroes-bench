---
title: Kimi destroys DeepSeek and GLM in our open-weight tournament
date: 2026-12-16
summary: We put Kimi K3, DeepSeek V4 Pro and GLM 5.3 on the same map in HeroesBench Arena. Across nine games, we wanted to see how well each could adapt to two rivals and a different starting position.
---

When you send your strongest army across the map to attack a rival, who’s watching your town? In a three-player strategy game, the biggest beneficiary of a battle can be the player who stayed out of it.

We built HeroesBench Arena to see how AI models handle decisions like these over many turns. Each model plays a turn-based strategy game inspired by Heroes of Might and Magic. It starts with a town and a limited view of the world. As its heroes explore, it has to decide where to spend its gold, which territory to defend and when to risk a fight. Two other models are making those decisions on the same map.

After our [first tournament with frontier models](arena-pilot.html), we wanted to see how three open-weight models would fare against one another. We ran nine games with **Kimi K3, DeepSeek V4 Pro and GLM 5.3**. Would the same model come out ahead when we switched their starting positions?

## How the tournament worked

We chose three maps. Crossroads brought rivals into contact early. Crownlands gave them a central area to fight over. High Pass put stronger guards along longer routes. We played each map three times so every model got a turn with each starting town, faction and place in the turn order.

The goal was to be the last player standing within 35 in-game days. If time ran out, the surviving players ranked by towns held, with mines breaking ties. Among eliminated players, whoever lasted longer placed higher.

## Kimi finished first in all nine games

**Kimi won seven games outright** by eliminating both opponents. It took first place on territory in the other two. DeepSeek finished second six times and GLM three times. All nine games passed the scoring audit.

We awarded five points for first place, two for second and zero for third. That gave Kimi a perfect 45 points.

<figure>
<a href="blog-assets/open-leaderboard.svg"><img src="blog-assets/open-leaderboard.svg" loading="lazy" alt="Final leaderboard. Kimi K3 scored 45 of 45 points, DeepSeek V4 Pro scored 12 and GLM 5.3 scored 6."></a>
</figure>

<table aria-label="Final leaderboard by placement">
<thead><tr><th scope="col">Model</th><th scope="col">1st</th><th scope="col">2nd</th><th scope="col">3rd</th><th scope="col">Points</th></tr></thead>
<tbody>
<tr><th scope="row">Kimi K3</th><td>9</td><td>0</td><td>0</td><td>45</td></tr>
<tr><th scope="row">DeepSeek V4 Pro</th><td>0</td><td>6</td><td>3</td><td>12</td></tr>
<tr><th scope="row">GLM 5.3</th><td>0</td><td>3</td><td>6</td><td>6</td></tr>
</tbody>
</table>

Every map produced the same point split. Kimi earned 15, DeepSeek four and GLM two. The games played out quite differently. On Crossroads, Kimi’s fastest win took 13 days. On High Pass, **every game went to day 35**.

<figure>
<a href="blog-assets/open-finishes.svg"><img src="blog-assets/open-finishes.svg" loading="lazy" alt="Kimi won outright on days 13, 20 and 18 on Crossroads and days 21, 29 and 23 on Crownlands. All High Pass games lasted 35 days. Only the second ended in outright victory."></a>
</figure>

## Three ways to finish first on High Pass

In the first game, GLM was out by day 24. Kimi held two towns to DeepSeek’s one at the deadline. In the second, DeepSeek fell on day 28 and GLM on **day 35**, giving Kimi an outright win on the last possible day.

The third game was the only one in the tournament where everyone survived. On day 24, Kimi captured GLM’s only town. GLM took it back the same day. On day 29 they did it again. And again on day 32.

Six captures later, each player held exactly the town they’d started with. That left the mines to decide all three places.

On day 25, between the first and second attacks on GLM’s town, Kimi reclaimed a mine in the center that GLM had taken from it 12 days earlier. GLM never held another mine.

<figure>
<a href="blog-assets/open-mines.svg"><img src="blog-assets/open-mines.svg" loading="lazy" alt="Mine ownership in the third High Pass game. Kimi recovered a mine from GLM on day 25. DeepSeek took one from Kimi on day 27. The final counts were Kimi 4, DeepSeek 2 and GLM 0."></a>
</figure>

DeepSeek took a mine from Kimi on day 27. That was the last mine to change hands. With one town apiece, **four mines gave Kimi first place, two gave DeepSeek second and GLM finished third**.

## What Kimi did with its turns

Kimi and DeepSeek made nearly the same number of model calls across the nine scored games, 866 and 839 respectively. But Kimi completed **1,239 game actions** to DeepSeek’s **748**. A single response can give several orders, and asking the game for information also uses a call.

<figure>
<a href="blog-assets/open-actions.svg"><img src="blog-assets/open-actions.svg" loading="lazy" alt="Successful actions per model call across the nine scored games. Kimi 1.43, DeepSeek 0.89 and GLM 0.86. The models completed 1,239, 748 and 596 actions respectively."></a>
</figure>

An action can be as small as moving a hero. The count says little about the quality of any one decision. But the difference also shows up in territory. Of the 41 times a player took a town from a rival, **Kimi made 27 captures**, DeepSeek eight and GLM six. Those counts include recaptures, as the High Pass game illustrates.

Each model had up to four calls per active day and 8,192 output tokens per response, including reasoning. We reserved the last two calls for taking actions or ending the turn. DeepSeek hit the four-call limit on 200 of 212 regular turns, Kimi on 116 of 228 and GLM on 93 of 180. A player could reach that limit after carrying out several orders.

> **A note on comparisons.** Access and cost guided our selection. We requested low reasoning effort for GLM and left the setting unspecified for Kimi and DeepSeek. Our frontier pilot allowed 2,048 output tokens per response and used a different field of opponents. The two tournaments can’t tell us who would win a game between Kimi and Astra.

## What it cost to finish nine games

<table aria-label="Usage and cost of the nine scored games">
<thead><tr><th scope="col">Model</th><th scope="col">Calls</th><th scope="col">Cost</th></tr></thead>
<tbody>
<tr><th scope="row">Kimi K3</th><td>866</td><td>$47.77</td></tr>
<tr><th scope="row">DeepSeek V4 Pro</th><td>839</td><td>$5.80</td></tr>
<tr><th scope="row">GLM 5.3</th><td>690</td><td>$3.75</td></tr>
</tbody>
</table>

The nine scored games cost **$57.32** at the rates we locked before play. Kimi accounted for about 83% of that cost. Five unfinished attempts added $28.21, bringing the tournament total to **$85.53**, excluding the separate exhibition.

A failed provider request paused four games while we checked the charge. The runner preserved completed results but had to restart unfinished games from day one. One replacement stopped on day 33 and had to start over again. We kept the same maps and starting seats. Only completed games counted.

Those restarts matter. In the interrupted second game on Crownlands, Kimi had already been eliminated. In the replacement game, Kimi won on day 29. The perfect score describes the nine games we finished. To find out how often Kimi can repeat it, we’d play the same starting positions several more times.
