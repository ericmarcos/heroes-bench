---
title: We trained a battle policy in generated worlds. Did it help in VCMI?
date: 2026-12-24
summary: A small policy practiced only in worlds our engine made up. Then we tested it in a different engine, against an opponent it had never met.
---

Every Heroes-Bench game takes place in a world our engine has just made up. That makes it hard to win from memory. It also raises a fair question: is anything learned in those worlds useful anywhere else?

We now have a first answer, for one narrow case. We trained a small policy on generated battles and then tested it in [VCMI](https://github.com/vcmi/vcmi), an open-source engine for *Heroes of Might and Magic III*. **Its win rate against VCMI’s own battle AI rose from 41.9% to 47.6%.** It still lost more often than it won.

## A very small player

The policy isn’t a language model. In a battle, both engines can list every legal order a unit has: where to move, whom to attack, which spell to cast. The policy gives each order a score from 22 numbers, such as how much damage the order should deal, how much it will take in return and how many enemies can reach the unit afterwards. It plays the order with the highest score.

Training only changes how much each number counts. We started from weights written by hand, tried variations and kept the ones that won more. Each training run played 6,144 battles against our engine’s battle AI and took three to four minutes with seven processes.

Every one of those battles came from a newly generated world with its own creatures. The policy never saw VCMI or a Heroes III creature during training.

## The test

We built 240 battles that both engines can start with the same armies, heroes and positions. The match isn’t perfect. Their hex grids are offset slightly, and each engine rolls its own dice. The policy played each one from both sides. We wrote down the question, the test battles and the rule for calling it a success before training began.

The same policies also played three tests in our own engine: those same 240 battles, battles from new generated worlds, and battles under a fixed set of rules modeled on Heroes III.

<figure>
<a href="blog-assets/transfer-gains.svg"><img src="blog-assets/transfer-gains.svg" loading="lazy" alt="Change in win rate after training, in percentage points. VCMI plus 5.7, the same battles in our engine plus 2.9, new generated worlds plus 1.9 and Heroes III-style rules plus 0.2. The intervals for the last two include zero. Individual training runs range from minus 5.0 to plus 9.4."></a>
</figure>

<table aria-label="Win rate before and after training on generated worlds">
<thead><tr><th scope="col">Test</th><th scope="col">Before</th><th scope="col">After</th><th scope="col">Change</th><th scope="col">95% interval</th></tr></thead>
<tbody>
<tr><th scope="row">VCMI</th><td>41.9%</td><td>47.6%</td><td>+5.7</td><td>+3.1 to +8.5</td></tr>
<tr><th scope="row">Same battles, our engine</th><td>52.7%</td><td>55.6%</td><td>+2.9</td><td>+0.5 to +5.6</td></tr>
<tr><th scope="row">New generated worlds</th><td>54.2%</td><td>56.1%</td><td>+1.9</td><td>−0.6 to +4.4</td></tr>
<tr><th scope="row">Heroes III-style rules</th><td>53.4%</td><td>53.6%</td><td>+0.2</td><td>−1.8 to +2.4</td></tr>
</tbody>
</table>

The VCMI result was the one we had committed to, and it passed: the whole interval is above zero. The gain on the same battles in our own engine was smaller. On new generated worlds and on the Heroes III-style rules, we can’t tell the change from zero.

The largest gain came in the engine the policy hadn’t trained in. We haven’t tested why.

## What should make you cautious

**Training runs differed a lot.** We trained the policy three times with different random seeds. In VCMI the three gained 9.4, 4.6 and 3.1 points. On the same battles in our engine, one gained 9.2 points and another lost 2.7. The intervals above cover the choice of battles. They don’t cover the luck of a training run, and with only three runs a fourth could plausibly gain nothing.

**Variety didn’t help.** One of our secondary predictions was that a new world for every battle would beat practicing in a single generated world. In VCMI the two were 0.3 points apart, with an interval from −1.5 to +1.9. For a policy this small, one world seems to have been enough.

**Practicing in VCMI itself worked at least as well.** Policies trained there gained 7.5 points in VCMI. Our engine’s advantage is speed, at roughly a fifth of the training time.

**The battles were simple.** They used 84 of VCMI’s 141 creatures, open ground and three damage spells. We didn’t test sieges or whole games in VCMI.

We also restarted once. Early training exposed a bug in the code that connects our tools to VCMI. We fixed it and froze a new plan before any policy finished training or played a test battle.

## What this says about the benchmark

It says that the two engines agree on enough of what makes a good battle order for practice in one to pay off in the other. It doesn’t say that a language model that plans well in Heroes-Bench will plan well in VCMI, or at work. That needs a different experiment, with the same models on both sides of the comparison.

The [results for every run](https://github.com/ericmarcos/heroes-bench/blob/main/results/transfer.csv) are in our public repository, including the tests against the starting policy. The engine and the battles themselves are still private. More training runs would show how much of the gain is luck. A larger policy might make better use of all those worlds.
