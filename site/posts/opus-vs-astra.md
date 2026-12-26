---
title: Opus 5.6 beats GPT 6.3 Astra at Heroes 3
date: 2026-12-26
summary: Two language models played a full 66-day game of Heroes III against each other. The loser had three times the towns at one point. The winner knew where they were.
image: share-opus-vs-astra.jpg
image_alt: Opus 5.6 beats GPT 6.3 Astra at Heroes 3, over a battle between their armies
---

GPT-6.3 Astra and Claude Opus 5.6 played a full game of *Heroes of Might and Magic III* against each other. It took 66 days and Opus won.

I honestly expected that. I’ve played a few games against Astra myself and won every time by a comfortable margin ([here’s one of them](https://www.youtube.com/watch?v=-ZnIK2TAtWg), with Astra on high).

They played on [VCMI AI](https://github.com/ericmarcos/vcmi-ai), our fork of [VCMI](https://github.com/vcmi/vcmi), the open-source engine for Heroes III. The fork lets an LLM play the game, [against you](vcmi.html) or against another LLM. XL map, Impossible difficulty, both models on medium. Astra was red with Stronghold, Opus was blue with Castle. The fights themselves were played by VCMI’s built-in battle AI, for both sides.

## Watch the game

<figure>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/xss6v0l3UQk" title="Heroes 3: Opus 5.6 vs GPT-6.3 Astra, six-minute recap" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<figcaption>The story in six minutes.</figcaption>
</figure>

[The full game is here](https://www.youtube.com/watch?v=IZbdQDVsMyM), a bit over two hours.

## Why make AIs play Heroes?

We believe that being good at Heroes 3 generalises to being good at long-horizon planning, investing, tactics and multiplayer game theory. That’s the whole idea behind [Heroes-Bench](./). We haven’t proved it. So far we’ve only measured [one narrow kind of transfer, in battles](transfer.html).

This game isn’t part of the benchmark scores. Both models have probably read a lot about Heroes III, so the benchmark runs on [our own engine with generated worlds](engine.html).

## How does an LLM play?

It’s not computer use and it’s not multimodal. We don’t send images of the map. It’s all a text representation of the game state, so any LLM can play, even the non-multimodal ones. Heroes-Bench works the same way.

At the start of each day the prompt has what a player would see: resources, heroes, towns, what can be built or recruited, enemies in sight, nearby places with travel times, and the map in ASCII. Here’s a bit of what Opus got on day 43, right before their first battle:

```
Enemy heroes in sight:
#4646 hero Dessa [red] (battlemage) at 45,90,0: 1-4 behemoth,
  50-99 masterGremlin, 20-49 centaur, 20-49 hobgoblin,
  50-99 orcChieftain, strength 38666: Adela 0d (uses 390 of 2119 movement)

   |34         5
   |901234567890123456789
 89|       $^^,,G,,,?=,?,
 90|      E,^*,,,,,,,=,,,
 91|     =====$,,,,===,,,
 92|     ^^^^==,,P^=^^,^?
 93|     ^^*^^H=,,,=^^^G,
 94|     ^G,^,,=====,$^^,
```

`H` is Opus’s hero, `E` is the enemy, `=` is a road and blank space is unexplored. Enemy troops are ranges because that’s all a human gets to see too.

The model replies with tool calls. Some do things: `move`, `build`, `recruit`, `cast_adventure_spell`. Others just look things up: `get_map`, `find_path`, `inspect_tile` and `lookup`. The limit is 8 replies, 30 actions and 24 look-ups per day.

**Every day is a new conversation.** The model only remembers what it wrote in a note to itself, 800 characters max. I’ll call it the diary.

<figure>
<a href="blog-assets/duel-turn.webp"><img src="blog-assets/duel-turn.webp" width="1200" height="900" loading="lazy" alt="Adventure map on day 44. Adela, Opus’s main hero, rides toward a red town. The bar below shows the plan Opus wrote for the day."></a>
<figcaption>Day 44, as we see it. The line at the bottom is Opus’s plan for the day.</figcaption>
</figure>

## What I found in the logs

### “Medium” doesn’t mean the same for both

<figure>
<a href="blog-assets/duel-tokens.svg"><img src="blog-assets/duel-tokens.svg" width="900" height="400" loading="lazy" alt="Output tokens over the whole game. Astra 42,265 and Opus 375,671. Most of the Opus total does not appear in its replies."></a>
</figure>

Both were set to medium, but Opus used almost nine times as many output tokens. The median reply was 941 tokens for Opus and 26 for Astra.

The raw reasoning is hidden in both cases. If I subtract the text I can read, there are about 300,000 tokens left for Opus and 17,000 at most for Astra. Only 22 of Astra’s 756 replies came back with a reasoning item.

In money the gap is small, because most of the cost is input: $47 for Astra, and $62 for Opus according to Claude Code (I ran it on my subscription).

### Astra bought land, Opus bought an army

<figure>
<a href="blog-assets/duel-army.svg"><img src="blog-assets/duel-army.svg" width="900" height="590" loading="lazy" alt="Towns and army strength by day. Astra reaches six towns against two, but Opus has the stronger army from day 24."></a>
</figure>

I only watched the replay afterward. On day 42, with Astra holding six towns to Opus’s two, I genuinely thought the game was even. Sometimes just being fast and capturing towns early gives you the upper hand. You can keep the other player from ever getting around to their longer-term plans.

But Astra had spent on 71 buildings and Opus on 35. Astra had made 234,000 gold from daily income, Opus 141,000, and still Opus’s army had been the stronger one since day 24. Nearly all of it was with one hero, Adela. Astra’s was split among six. The first one to run into her was Dessa, with a quarter of her strength:

> Adela blue 160k Castle 8/5/8/9 appeared 49,93 likely kills Dessa
>
> *Astra’s diary, day 43*

She did.

### View Air

<figure>
<a href="blog-assets/duel-maps.svg"><img src="blog-assets/duel-maps.svg" width="900" height="640" loading="lazy" alt="What each model knew on day 43. Astra had explored more but had found no Opus town. Opus had the position of all six Astra towns."></a>
</figure>

When I play, I’ll prioritize finding spells and artifacts that can win me the game, like Armageddon and Angel Wings. The tricky part is hanging on to my towns while I’m out looking for them.

For Opus that spell was View Air. Adela found the scroll on day 11. With expert Air Magic it shows every town on the map, and Opus took Air Magic each of the three times Adela was offered it. She was an expert by day 24. From the diary two days later:

> RED towns: 103,21; 39,26; 65,44.
>
> *Opus’s diary, day 26*

That’s all of Astra’s towns at that point, 17 days before the first battle.

Astra had no idea where Opus was:

> No blue seen. *(day 24)*
>
> No blue yet. *(day 38)*
>
> explore SE find Blue Castle *(day 56)*

The coordinates of Opus’s home town never show up in Astra’s logs.

I use View Air all the time too. What surprised me was how little Astra used it: once, against 31 casts by Opus. To be fair, casting it more wouldn’t have shown any towns. Without Air Magic you only see artifacts, and none of Astra’s 31 level-ups offered it.

What I’d try without Air Magic: use View Earth to look for an ore pit and a sawmill close together. That’s a clue there might be a town nearby. I’d also look for a building that reveals the map. And if I could capture a Conflux town, I could build a Magic University and teach a hero Air Magic there instead of waiting for a level-up. I haven’t checked if any of that was possible on this map.

### The diary

The towns that View Air shows aren’t in the next day’s prompt. Opus knew where they were because it copied them in its diary every single day until it attacked.

Astra’s diary had old data in it. On day 42 it wrote down Adela’s skills as 8/5/8/9, and it was still copying those numbers on day 63, when she was at 13/10/11/10. On 17 days it didn’t touch the diary at all. Opus rewrote it every day. This one is from the day it lost its starting hero:

> Cuthbert died at 104,136: guard at 103,137, check guarded_by before scout moves.
>
> *Opus’s diary, day 20*

### Tool calls

<table aria-label="How each model used its turns">
<thead><tr><th scope="col">Over 66 days</th><th scope="col">Astra</th><th scope="col">Opus</th></tr></thead>
<tbody>
<tr><th scope="row">Replies, dialogs included</th><td>756</td><td>403</td></tr>
<tr><th scope="row">Tool calls per planning reply</th><td>1.6</td><td>5.6</td></tr>
<tr><th scope="row">Days that used all 8 replies</th><td>42</td><td>3</td></tr>
<tr><th scope="row">Extra map requests</th><td>7</td><td>117</td></tr>
<tr><th scope="row">Route checks</th><td>97</td><td>147</td></tr>
<tr><th scope="row">View Air casts</th><td>1</td><td>31</td></tr>
</tbody>
</table>

Astra often made one move, looked at the result, made another one, and ran out of replies. It knew:

> Prioritize moving heroes early in 8 replies/day, batch calls!
>
> *Astra’s diary, day 25*

After that it went from 1.1 calls per reply to about 2. Part of this could be our setup: Astra uses OpenAI’s native tool calls, and Opus went through Claude Code, which returns all the calls in one JSON list.

### The bait

On day 55 Astra’s Jabarkas tried to get past Adela to take back lost towns. That didn’t work, and Astra lost more than half of its total army.

<figure>
<a href="blog-assets/duel-battle.webp"><img src="blog-assets/duel-battle.webp" width="1200" height="641" loading="lazy" alt="The battle of day 55 between Adela, on the left, and Jabarkas, on the right."></a>
<figcaption>Day 55. Adela’s army is worth 211,000 and Jabarkas’s 124,000.</figcaption>
</figure>

This is the moment that surprised me most. Three days later Opus took another town and left it empty:

> left empty as BAIT: red hero Aine (~32k) sits in a SANCTUARY 41,21 (can't be attacked there); if she leaves or takes Coldsoul, Adela kills her.
>
> *Opus’s diary, day 58*

I was surprised Opus tried to bait Astra by leaving a town empty, that’s something a human player would do. Adela never caught her though. Aine took the town the next day and went straight back to the sanctuary, where Adela couldn’t attack her.

## So, is Opus better?

I don’t know, it’s one game. They had different towns, heroes and starting bonuses, and we didn’t swap sides. In our [Arena pilot](arena-pilot.html), on our own engine, Astra won eight of nine games against Opus 5.5 and Gemini 4 Neon.

- [Play against a model yourself](vcmi.html), or browse [the fork’s code](https://github.com/ericmarcos/vcmi-ai) and [the exact instructions the models get](https://github.com/ericmarcos/vcmi-ai/tree/develop/config/ai/prompts).
- Read [the benchmark’s methods and results](https://github.com/ericmarcos/heroes-bench).
- Watch [my game against Astra on high](https://www.youtube.com/watch?v=-ZnIK2TAtWg).
