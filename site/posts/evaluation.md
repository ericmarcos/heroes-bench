---
title: Evaluating decision models in Heroes-Bench
date: 2026-12-13
summary: Two models that can only pick from a list played our strategy tasks. Rewriting the list tripled one score and taught us what we were really measuring.
---

Heroes-Bench is a benchmark where AI models play a turn-based strategy game. Each game takes place in a freshly generated world with its own towns, resources and map. The model explores, builds and recruits over several weeks of game time, and we measure whether it reaches a goal such as capturing every town. A choice on day two can decide what is possible on day twenty, so the games test whether a model can plan ahead.

So far we have tested chat models, the kind that reason in text and call tools. They can play well, and they are slow and expensive. A single game can take thousands of steps, and our last small pilot cost close to $50.

Decision models are a newer kind of model built for one job: given a situation and a list of options, pick one. They answer in a fraction of a second for a tiny fraction of a cent. A long strategy game is, on paper, a long series of exactly that kind of choice. If these models could play, we could run hundreds of games for the price of one, and they would be a natural fit for anything that needs many quick decisions. We wanted to find out, so we gave two of them the same tasks.

It started badly. We asked a model called Jev to construct one building. Over 42 days it moved troops between its hero and its town 342 times. On 295 of those moves it was undoing the move it had just made. The building never went up.

My first reading was that Jev couldn’t plan. Then we looked at what we had actually shown it, and most of this post is about that. The short version: with decision models, the menu is part of the player. We changed the menu and Jev’s score tripled.

## What is a decision model?

The models in our [graded pilot](./#pilot) are chat models. They read the game state, think, call tools and keep notes. A decision model does none of that. It gets a question and a list of options and returns one pick, with a probability for each option. It writes no text and it remembers nothing between calls.

We ran TypeSafe Jev and GPT-6 Luna on the same eight tasks as the pilot. The 16 games took 8,414 calls and cost $1.28 in total, against $47.79 for the chat pilot’s 24.

The catch is that a game doesn’t come as a multiple-choice question. Somebody has to write the question and decide which options go on the list, in which order. That somebody was us.

## The first menus

Our first player asked two questions per move. First a category, such as one of your heroes, the town’s buildings or the market. Then an action inside that category. Movement options were sorted by distance, nearest first.

Scores run from zero for a player that does nothing to 100 for a simple scripted bot, averaged over eight tasks. Luna scored 43.2 and Jev 19.2. A player that picked at random from the same menus scored 11.0. Both models passed the four tasks that only asked them to accumulate something by day 21. Both failed all four tasks with a real goal, such as capturing every town.

The logs showed where the moves had gone:

- **The place you just left was at the top of the list.** In one game, 335 of Jev’s 340 hero moves went to its own town or to a mine it already owned, back and forth.
- **Every action could be undone, forever.** That’s the 342 troop transfers. Luna made 186 market trades in the same task.
- **The useful option was far down.** In the battle-hunting task, Jev saw a fight it was predicted to win without losses on 45 menus. It took one. In the other 44, that fight was ninth or lower on the list.
- **The question was the wrong one.** We asked “Which of these actions does the player take?” That invites a model to predict what comes next, and what came next in the history was more of the same loop.
- **The goal was missing.** In the construction task, nothing the models saw ever named the building they were supposed to finish.

## How fragile is a single pick?

Before changing the player we wanted to know how much one choice depends on presentation. We took 30 situations from the games and asked each model again, changing one thing at a time.

<figure class="chart">
<figcaption><strong>Answers that changed when we asked the same question differently</strong>Out of 30 game situations per model. Each bar spans all 30.</figcaption>
<p class="legend"><span><i class="jev"></i>TypeSafe Jev</span><span><i class="luna"></i>GPT-6 Luna</span></p>
<div class="pair"><span>Asked again, unchanged</span><div>
<div><span aria-hidden="true"><i class="jev" style="width:3.33%"></i></span><b>1</b></div>
<div><span aria-hidden="true"><i class="luna" style="width:6.67%"></i></span><b>2</b></div></div></div>
<div class="pair"><span>Ownership labels added</span><div>
<div><span aria-hidden="true"><i class="jev" style="width:6.67%"></i></span><b>2</b></div>
<div><span aria-hidden="true"><i class="luna" style="width:10%"></i></span><b>3</b></div></div></div>
<div class="pair"><span>Earlier days removed</span><div>
<div><span aria-hidden="true"><i class="jev" style="width:6.67%"></i></span><b>2</b></div>
<div><span aria-hidden="true"><i class="luna" style="width:13.33%"></i></span><b>4</b></div></div></div>
<div class="pair"><span>Options reordered</span><div>
<div><span aria-hidden="true"><i class="jev" style="width:16.67%"></i></span><b>5</b></div>
<div><span aria-hidden="true"><i class="luna" style="width:33.33%"></i></span><b>10</b></div></div></div>
<div class="pair"><span>Goal stated in the question</span><div>
<div><span aria-hidden="true"><i class="jev" style="width:23.33%"></i></span><b>7</b></div>
<div><span aria-hidden="true"><i class="luna" style="width:16.67%"></i></span><b>5</b></div></div></div>
<div class="pair"><span>Goal stated and reordered</span><div>
<div><span aria-hidden="true"><i class="jev" style="width:23.33%"></i></span><b>7</b></div>
<div><span aria-hidden="true"><i class="luna" style="width:40%"></i></span><b>12</b></div></div></div>
</figure>

Luna changed a third of its answers when we only shuffled the list. Jev cared more about the wording. With the goal in the question, it picked the kind of action we were hoping for in 23 situations instead of 18. Moving a good option to the top didn’t reliably help either model.

## The second menus

We rewrote the player. The question now states the goal. Destinations say who owns them. The order is shuffled on every call. A long prose history became a short list of today’s actions. We tried two layouts, one list with every action and the original two steps. We didn’t remove any legal move, including the reversals, and we didn’t script anything.

<figure class="chart">
<figcaption><strong>Overall score by model and menu</strong>Zero is doing nothing and 100 is our scripted reference bot. One game per task.</figcaption>
<p class="series">TypeSafe Jev</p>
<div class="bar"><span>First menus<small>Random picks 11.0</small></span><span aria-hidden="true"><i class="jev" style="width:19.2%"></i></span><b>19.2</b></div>
<div class="bar"><span>Rewritten, one list<small>Random picks 21.6</small></span><span aria-hidden="true"><i class="jev" style="width:53.7%"></i></span><b>53.7</b></div>
<div class="bar"><span>Rewritten, two steps<small>Random picks 11.5</small></span><span aria-hidden="true"><i class="jev" style="width:64%"></i></span><b>64.0</b></div>
<p class="series">GPT-6 Luna</p>
<div class="bar"><span>First menus<small>Random picks 11.0</small></span><span aria-hidden="true"><i class="luna" style="width:43.2%"></i></span><b>43.2</b></div>
<div class="bar"><span>Rewritten, one list<small>Random picks 21.6</small></span><span aria-hidden="true"><i class="luna" style="width:69.1%"></i></span><b>69.1</b></div>
</figure>

Same models, same worlds, new menus. Jev went from 19.2 to 53.7, and to 64.0 with two steps. Luna went from 43.2 to 69.1 and completed seven of the eight goals instead of four. In the task that rewards saving gold, Luna had spent its way down to 3,052. With the goal in the question it finished with 31,874. For scale, the chat version of GPT-5.6 Luna scored 101.0 on these tasks and GPT-6.3 Astra scored 247.5.

The troop loop disappeared. Jev made zero transfers on the construction task. It still didn’t finish the building, and neither did Luna. Removing a loop is not the same as planning.

## A new way to fail

With every action in one list, “End the day” sits next to everything else. Jev started choosing it a lot.

<figure class="chart">
<figcaption><strong>Days Jev ended without taking any action</strong>Two 60-day town capture tasks. Each bar spans all 60 days.</figcaption>
<p class="series">Capture every town</p>
<div class="bar"><span>First menus</span><span aria-hidden="true"><i class="jev" style="width:0"></i></span><b>0</b></div>
<div class="bar"><span>Rewritten, one list</span><span aria-hidden="true"><i class="jev" style="width:98.33%"></i></span><b>59</b></div>
<div class="bar"><span>Rewritten, two steps</span><span aria-hidden="true"><i class="jev" style="width:5%"></i></span><b>3</b></div>
<p class="series">Capture every town with few battles</p>
<div class="bar"><span>First menus</span><span aria-hidden="true"><i class="jev" style="width:0"></i></span><b>0</b></div>
<div class="bar"><span>Rewritten, one list</span><span aria-hidden="true"><i class="jev" style="width:95%"></i></span><b>57</b></div>
<div class="bar"><span>Rewritten, two steps</span><span aria-hidden="true"><i class="jev" style="width:43.33%"></i></span><b>26</b></div>
</figure>

With the first menus Jev was busy every day and got nowhere. With one list it sat out 59 of 60 days. Asking for a category first brought it back into the game, though it failed both tasks under all three menus. Waiting isn’t always wrong when you are saving up for something. Fifty-nine days of it probably is.

## What I take from this

- **We were scoring the menu along with the model.** The random player doubled its score on the one-list menus without getting any smarter. A decision model’s number means little without the same number for a player that picks blindly from the same options.
- **Ask the question you mean.** “Which action best increases your gold by day 21?” and “Which action does the player take?” got different answers from the same model in the same position.
- **Order is an input.** Sorting by distance looked harmless. It put “go back where you came from” first. We now shuffle and record the seed.
- **Read the menus before the scores.** Each of the five flaws above was visible in the logs within minutes. None of them was visible in a table of results.

I’d hold all of this loosely. Every number comes from a single game, and the rewrite changed several things together, so we can’t say how much of the gain belongs to the wording, the labels or the order. Jev’s lead with two steps rests on one task where it reached hero level seven. On six games in fresh worlds each rewritten player beat the original five times, which is encouraging and still small.

For comparisons between models we now keep the interface fixed and report interface changes as their own experiment. Next I want to know who should decide when a day is over. Should “end the day” be one option among many, or a separate question? After that, we’ll let the model ask for information before it acts and carry an intention from one day to the next. Those are the things a chat model gets for free, and the cheapest player we have doesn’t.
