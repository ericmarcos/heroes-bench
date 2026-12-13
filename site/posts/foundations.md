---
title: Why I started Heroes-Bench
date: 2026-11-29
summary: My background, the questions that led me here and why I think strategy games are worth studying.
---

I have been playing *Heroes of Might and Magic III* for 25 years and building software for almost as long, including ten years as co-founder and CTO of Hubtype. When language models started solving single-turn coding and reasoning benchmarks with ease, I kept coming back to a different question: how well do they plan when an early choice quietly constrains what is possible two weeks later?

## The decision that stayed with me

In turn-based strategy, the hardest turns rarely look dramatic when you take them. On day six you might have just enough gold to upgrade your town hall for higher daily income, or to put up a creature dwelling in time for next week’s recruits on day eight. Add one extra building prerequisite and upgrading the hall pushes the dwelling back by a full week—changing which passes your hero can clear and which mines you can hold before a deadline.

Real projects fail in similar ways. You commit capital before you know what lies past the next fork, discover a missing prerequisite too late, or keep investing in slow payoffs when the remaining horizon no longer justifies them. A simulated campaign compresses those multi-week feedback loops into a sequence we can inspect and replay deterministically.

## Why build a separate procedural engine?

I started by connecting language models to *Heroes III* directly through [VCMI AI](https://github.com/ericmarcos/vcmi-ai), an unofficial fork of the open-source VCMI engine. Watching models play a familiar game made the evaluation questions concrete, especially when a model had to choose between immediate tactics and long-term development.

But a fixed commercial game has fixed factions, fixed building trees and decades of published openings. If a model plays Castle well, it is hard to tell whether it reasoned through the economy or recalled a familiar pattern. Building an independent engine for [Heroes-Bench](./) let us generate the factions, construction prerequisites and maps together, hold a world fixed while changing the objective, and replay every episode headless to verify both wins and losses.

## What would change my mind?

A benchmark is only as useful as the evidence behind it. Right now, our solo pilots show clear differences in how models manage resources, prerequisites and deadlines—and they also exposed flaws in our own early scoring and menus. Before drawing conclusions beyond generated games, I want to see two things: repeated trials on fresh, verified worlds where every deadline is known to be solvable, and transfer tests checking whether models that adapt well in unfamiliar worlds also perform better on independent scheduling and budgeting problems. If strong performance stays narrow to familiar maps, that will tell us the benchmark is measuring less than we hoped.
