---
title: Opus 5.6 beats GPT 6.3 Astra at Heroes 3
date: 2026-12-26
summary: Two language models played a full 66-day game of Heroes III against each other. The loser had three times the towns at one point. The winner knew where they were.
image: share-opus-vs-astra.jpg
image_alt: Opus 5.6 beats GPT 6.3 Astra at Heroes 3, over a battle between their armies
---

I gave GPT-6.3 Astra and Claude Opus 5.6 the same *Heroes of Might and Magic III* map and let them play until one was out. On day 42 Astra had six towns and Opus had two. On day 66 Astra had none.

The game ran in [VCMI AI](https://github.com/ericmarcos/vcmi-ai), our fork of the open-source engine [VCMI](https://github.com/vcmi/vcmi). The fork lets a language model take any player’s seat, [against you](vcmi.html) or against another model.

Both models played at medium reasoning effort on an extra-large map, on Impossible difficulty. Astra got Stronghold, in red. Opus got Castle, in blue. They decided where to explore, what to build and whom to attack. VCMI’s own AI fought the battles for both, so this was a contest of planning, not battle tactics.

## Watch the game

<figure>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/xss6v0l3UQk" title="Heroes 3: Opus 5.6 vs GPT-6.3 Astra, six-minute recap" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<figcaption>The story in six minutes.</figcaption>
</figure>

Got a bit more than two hours? Here’s [the full game](https://www.youtube.com/watch?v=IZbdQDVsMyM).

## Why make AIs play Heroes?

Winning at Heroes takes many of the skills we want from AI agents. You plan weeks ahead, choose between spending now and investing for later, and act on partial information against someone who wants to beat you.

Our bet with [Heroes-Bench](./) is that being good at this carries over to long-horizon work in general. It’s still a bet. The only transfer we’ve measured so far is [a narrow one, in battles](transfer.html).

Heroes III is a famous game, and both models have probably read a lot about it. That’s why the benchmark uses [its own engine and generates new worlds](engine.html), and why this game doesn’t count toward its scores. It’s still a good way to find out what’s worth measuring.

## How does a language model play?

Everything is text. There are no screenshots and no mouse clicks, so even models that can’t see images can play. Heroes-Bench works the same way.

Every morning the model gets a report with everything its player can see: resources, heroes, towns, what it can build or recruit, enemies in sight, and nearby places with their travel time. It also gets a map in ASCII. This is a trimmed piece of what Opus read on day 43, the morning of their first battle:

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

`H` is Opus’s hero, `E` is the enemy, `=` is a road and blank space is unexplored. Enemy troops come as ranges, just as a human player sees them.

The model answers with tool calls. Some act: `move`, `build`, `recruit`, `cast_adventure_spell`. Others only look: `get_map`, `find_path`, `inspect_tile` and `lookup`, for anything too far away or too detailed for the report. Each day allows 8 replies, 30 actions and 24 look-ups.

**Each day is also a brand-new conversation.** All that survives the night is a note of up to 800 characters that the model writes to itself. I’ll call it the diary.

<figure>
<a href="blog-assets/duel-turn.webp"><img src="blog-assets/duel-turn.webp" width="1200" height="900" loading="lazy" alt="Adventure map on day 44. Adela, Opus’s main hero, rides toward a red town. The bar below shows the plan Opus wrote for the day."></a>
<figcaption>The same game, drawn for humans. The bottom line is Opus’s own plan for day 44.</figcaption>
</figure>

## What I found in the logs

### “Medium” isn’t a unit

<figure>
<a href="blog-assets/duel-tokens.svg"><img src="blog-assets/duel-tokens.svg" width="900" height="400" loading="lazy" alt="Output tokens over the whole game. Astra 42,265 and Opus 375,671. Most of the Opus total does not appear in its replies."></a>
</figure>

With the same effort setting, Opus wrote almost nine times as many tokens. Its median reply took 941 tokens. Astra’s took 26.

We don’t get to see the raw reasoning of either model, but we can estimate its size by subtracting the text we can read. That leaves roughly 300,000 tokens for Opus and at most about 17,000 for Astra. Only 22 of Astra’s 756 replies came back with a reasoning item.

So “medium” seems to mean something quite different to each provider. The cost gap was much smaller, because most of the bill is input. Astra’s API bill was $47, and Claude Code valued Opus’s usage at $62 (it ran on a subscription).

### Astra bought land, Opus bought an army

<figure>
<a href="blog-assets/duel-army.svg"><img src="blog-assets/duel-army.svg" width="900" height="590" loading="lazy" alt="Towns and army strength by day. Astra reaches six towns against two, but Opus has the stronger army from day 24."></a>
</figure>

Through day 42, Astra’s daily income added up to 234,000 gold and Opus’s to 141,000. Yet Opus had the stronger army from day 24 on. Astra had put up 71 buildings by then. Opus had put up 35, most of them in one town.

Opus also kept its army together. On the morning of day 43, 99% of its strength marched with one hero, Adela. Astra’s was split among six. The first to meet Adela was Dessa, with a quarter of Adela’s strength. Astra saw it coming:

> Adela blue 160k Castle 8/5/8/9 appeared 49,93 likely kills Dessa
>
> *Astra’s diary, day 43*

She did.

### Opus had a satellite

<figure>
<a href="blog-assets/duel-maps.svg"><img src="blog-assets/duel-maps.svg" width="900" height="640" loading="lazy" alt="What each model knew on day 43. Astra had explored more but had found no Opus town. Opus had the position of all six Astra towns."></a>
</figure>

On day 11, Adela found a scroll with View Air, a cheap spell that reveals distant things on the map. With expert Air Magic, it shows every town. Opus picked Air Magic each time Adela was offered it, and she became an expert on day 24. Two days later, Opus wrote this down:

> RED towns: 103,21; 39,26; 65,44.
>
> *Opus’s diary, day 26*

Those were all of Astra’s towns, 17 days before the first battle. Opus went on to cast the spell 31 times.

Meanwhile, Astra was looking for Opus on foot:

> No blue seen. *(day 24)*
>
> No blue yet. *(day 38)*
>
> explore SE find Blue Castle *(day 56)*

As far as I can tell, it never found that castle. The coordinates of Opus’s home town don’t appear anywhere in Astra’s logs.

Some of this was luck. Astra had the spell too from day 24, but none of its heroes’ 31 level-ups offered Air Magic, and without it the spell only shows artifacts. Astra cast it once.

### The diary was the real memory

View Air only gives a glimpse, and the next morning’s report didn’t list the towns it had shown. Opus still knew where they were because it had written them down, and it copied them forward every day until the attack.

Astra’s diary shows the opposite risk. On day 42 it noted Adela’s skills as 8/5/8/9 and repeated those numbers through day 63. By then she was at 13/10/11/10. Astra also left its diary untouched on 17 days, while Opus rewrote its own every day, sometimes with a lesson:

> Cuthbert died at 104,136: guard at 103,137, check guarded_by before scout moves.
>
> *Opus’s diary, day 20*

### They used their turns differently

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

Astra tended to make one move, look at the result and make the next, which burns through the daily replies. It noticed, and left itself a reminder:

> Prioritize moving heroes early in 8 replies/day, batch calls!
>
> *Astra’s diary, day 25*

It improved from 1.1 calls per reply to about 2, still far from Opus. The setup may explain part of this. Astra used OpenAI’s native tool calls, while Opus ran through Claude Code and returned its calls as one JSON list.

### One big battle and one trap

The biggest battle came on day 55, when Astra’s Jabarkas tried to slip past Adela to retake lost towns. It cost Astra more than half of its total army.

<figure>
<a href="blog-assets/duel-battle.webp"><img src="blog-assets/duel-battle.webp" width="1200" height="641" loading="lazy" alt="The battle of day 55 between Adela, on the left, and Jabarkas, on the right."></a>
<figcaption>Day 55. Adela’s army is worth 211,000 and Jabarkas’s 124,000.</figcaption>
</figure>

Three days later, Opus took a town and left it empty on purpose:

> left empty as BAIT: red hero Aine (~32k) sits in a SANCTUARY 41,21 (can't be attacked there); if she leaves or takes Coldsoul, Adela kills her.
>
> *Opus’s diary, day 58*

It half worked. Aine took the town the next day, but went straight back to the sanctuary, where Adela couldn’t attack her.

## So, is Opus better?

One game can’t tell us. The models had different towns, starting heroes and starting bonuses, and we didn’t swap sides. In our [Arena pilot](arena-pilot.html), on a different engine, Astra won eight of nine games against the older Opus 5.5 and Gemini 4 Neon.

What I take from it is a list of things to measure: how much a model scouts, whether it keeps its notes fresh, and how much it really thinks at a given setting. Settling who’s better will take many more games, with the sides swapped.

If you’d like to dig further:

- [Play against a model yourself](vcmi.html), or browse [the fork’s code](https://github.com/ericmarcos/vcmi-ai) and [the exact instructions the models get](https://github.com/ericmarcos/vcmi-ai/tree/develop/config/ai/prompts).
- Read [the benchmark’s methods and results](https://github.com/ericmarcos/heroes-bench).
- Watch [me play against Astra on high](https://www.youtube.com/watch?v=-ZnIK2TAtWg). It went better for the human.
