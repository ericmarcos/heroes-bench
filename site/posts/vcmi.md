---
title: Playing against language models in VCMI
date: 2026-12-03
summary: Why we forked VCMI, how to set up a model opponent and what we want to try next.
---

[VCMI](https://github.com/vcmi/vcmi) is an open-source engine for *Heroes of Might and Magic III*, built and maintained by the VCMI team. It lets you play the original game on modern systems and comes with its own computer opponents. [VCMI AI](https://github.com/ericmarcos/vcmi-ai) is our unofficial fork of it. The fork adds one thing: you can hand a computer player’s seat to a language model and play a normal game against it.

We built it because the best way I know to understand how a model plays is to play against it. In a real game I can see whether it spends its gold on troops or on a building that pays off next week, and I can attack its town the next day to find out if that was a good idea. The fork also has a mode for replaying a single battle with different players on each side.

This post explains how model opponents work in the fork, how to set up a game and what we want to add next. The fork is a separate project from the [Heroes-Bench](./) benchmark, and games played in it don’t count toward benchmark scores.

## Who plays Tan?

In the new-game lobby, click the name of a computer player. You can give each color a different opponent. Keep a familiar VCMI opponent in one seat, put a model in another and play against both.

<figure>
<img src="blog-assets/vcmi-opponents.png" width="610" height="936" loading="lazy" alt="The Tan player’s opponent picker with Claude Haiku 5.5 and Jev selected as a pair.">
<figcaption>One seat, two jobs. In the highlighted pairing, Claude Haiku 5.5 plans on the adventure map and Jev chooses moves in battle.</figcaption>
</figure>

A chat model can use tools to recruit troops, move heroes and build in town. It can post a short plan in the game chat. A decision model gets a list of options and picks one. The difference matters when a battle starts. A single day’s plan might take one chat request, while a battle can involve a fresh decision every time a unit acts.

By default, VCMI’s BattleAI handles combat for chat models. Decision models take their own battle turns, with help available when confidence is low. Right-click a player’s name to check who controls battles before you start.

## A loss worth looking at

In one of our [early test games](https://github.com/ericmarcos/vcmi-ai/blob/develop/docs/ai/PLAN-ai-opponents.md), VCMI’s Nullkiller2 defeated Jev on day 33. The game asked Jev for 282 battle moves. How many of those moves did it actually get to play?

On 123 of those turns the fork handed control to BattleAI because Jev’s confidence was low. That’s a useful safety net if you’re waiting for the computer to finish its turn. It also makes the result hard to interpret. If I change the confidence threshold, I’m effectively changing who plays the game. That’s why we record when another controller takes over.

## Try a game

1. **Build the fork.** Follow the [build and installation guides](https://github.com/ericmarcos/vcmi-ai/blob/develop/docs/Readme.md) for your operating system. Build from the fork’s `develop` branch and supply the game data from your own copy of Heroes III.
2. **Connect a provider.** For a direct connection, set one of `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` or `OPENROUTER_API_KEY` in your environment. You can also use a LiteLLM proxy. The [configuration template](https://github.com/ericmarcos/vcmi-ai/blob/develop/AI/.env.example) lists the settings. Keep keys out of source control.
3. **Check the model list.** Run the first command below from a terminal where the built client is on your path. Check that your preferred model appears. The second command opens the client with a small game budget.

```
vcmiclient --ai-check
vcmiclient --ai-max-cost-usd 1
```

Start a new game, select a small map and open **Advanced Options**. Leave one color for yourself. Click a computer player’s name, select a model, confirm and press **Begin**.

The example sets a $1 budget shared by all model players. The default is $20. The client estimates the next call’s cost and switches to scripted play when the budget runs out. A final call can put you over the estimate. For a first game, watch the spend indicator and check the chat for handoffs.

## Replay just the battle

To isolate a tactical question, open **Battle Mode** in the lobby. Pick a hero and army for each side, keep one side for yourself and assign a model to the other. Try a small defending army behind walls, then swap sides. How much do the walls help each player? Open **AI Notes** to inspect the model’s choices after the moves take effect.

<figure>
<img src="blog-assets/vcmi-battle.png" width="1054" height="718" loading="lazy" alt="Battle Lab result showing casualties after five rounds and controls to repeat, change the seed, swap sides or edit the setup.">
<figcaption>Battle Lab during an interface test. A simulated provider supplied the replies, so the cost and timing shown here are test data.</figcaption>
</figure>

For a longer comparison, save the setup as JSON. The fork’s [batch runner](https://github.com/ericmarcos/vcmi-ai/blob/develop/AI/python/battle_batch.py) can play a series of battles without opening a window. Start with the same armies and seed, then vary the seed to see how much the result depends on randomness.

## What I’d like to try next

First, I’d like to make the setup easier. The plan is an in-game settings screen where you can test the connection, preview the available models and set a budget. I’d also like to run more games with both sides swapped and report how often the model played its own moves alongside the win rate.

The fork gives us a familiar game in which to notice questions like these. [Heroes-Bench](./) uses a separate engine so we can vary the rules, factions and maps and test those questions under controlled conditions. The games described here don’t contribute to the benchmark scores.
