---
title: How the engine generates new worlds
date: 2026-12-06
summary: How we turned the strategic choices in Heroes of Might and Magic into a game with new factions, maps and trade-offs.
---

Heroes-Bench is a benchmark where AI models play a turn-based strategy game. The game is inspired by *Heroes of Might and Magic III*, but it doesn’t run on the original. We wrote our own engine, and it generates a new world for every task: the factions, their creatures, what each building requires, the resources and the map.

We did this for one reason. A model has probably read a great deal about any well-known game, so when it plays that game well we can’t tell planning from memory. In a generated world the rules are consistent but unfamiliar. The player has to work out what matters from what it can inspect in front of it.

This post describes what the engine generates and why. The thing we most wanted to keep from the original is that decisions are connected across days. What you build in town this week determines which army you can recruit next week and which roads you can take with it. The next section walks through one example.

## Give the player a reason to count days

Say it’s day six. You have enough gold to improve your town hall, which will pay you more every morning. You also want to recruit a new kind of creature from a dwelling before your hero leaves town on day eight. Should you build the hall first?

It depends on the calendar. In our engine, a town can put up one building a day. A new creature dwelling opens with a group of recruits available to hire. At the start of each week, every existing dwelling gets another group. The first new week starts on day eight.

Suppose the dwelling is ready to build. You can improve the hall on day six, build the dwelling on day seven and have two groups available to hire on the morning of day eight. You still need enough gold to hire them, which is where that extra income helps.

Now suppose the dwelling needs a workshop first. Spend day six on the hall and the earliest you can finish the dwelling is day eight. The weekly recruits have already arrived by then. You get the initial group, and the next one is due on day fifteen.

One extra prerequisite just changed the cost of a day’s delay. I like this example because the engine never has to award points for planning ahead. The consequence is right there in the number of troops your hero can take down the road.

## Generate the faction as well as the map

A fresh map can move a mine to the other side of a mountain while leaving your favorite opening intact. We wanted to vary what makes the mine worth visiting in the first place.

Each world has a shared set of resources. Within that world, the engine generates factions with their own creatures, recruitment costs and building requirements. A town can depend on a particular material for its strongest troops. Another faction might need a different material, or have several buildings to finish before it can use the same one.

The player can inspect the dependencies in their own town. That’s crucial. A player should be able to work backward from the army they want, find the earliest day they can recruit it and figure out what their hero needs to bring home. Changing the names alone would leave that calculation untouched.

## Let the map complicate the plan

We generate regions connected by passages, some guarded. A hero has limited movement each day, and unexplored ground stays hidden. You can know exactly how much material your town needs and still be unsure whether the nearest road will get you to a mine in time.

Consider a fork in the road. One branch leads to a visible pile of resources. The other disappears into unexplored territory. If the pile covers the cost of tomorrow’s building, taking it could keep your schedule intact. If you’ll need that resource every day, spending the afternoon looking for a mine starts to make sense. The town gives you a reason to explore, and each discovery gives you a reason to revisit the plan.

## Make the same question playable twice

For an experiment, we need to be able to get back to that fork. We can regenerate a world and replay the recorded actions to check that they lead to the same outcome. We can also start a fresh game in the same world and change what counts as success.

One comparison I’d like to make is to give a player the same town and two different departure dates. Does it skip the hall when the army has to leave sooner? Does that choice change again when the dwelling no longer needs the workshop?

We’d first need to establish that the player can assemble the army by either date. Then we’d need to repeat the comparison across unfamiliar factions and maps. A player might get day six right simply because it always builds dwellings first. The interesting result would be seeing it choose the hall on the days it can afford to.
