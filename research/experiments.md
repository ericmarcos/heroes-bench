# Development studies

## Battle transfer study · 23 December 2026

A policy that scores each legal battle order from 22 numbers was trained on generated Heroes-Bench battles, then tested in VCMI against its battle AI. The question, test battles and success rule were fixed before training. Its win rate rose from 41.9% to 47.6%, a change of 5.7 points with a 95% interval from 3.1 to 8.5. The primary hypothesis was supported.

The three training runs gained 9.4, 4.6 and 3.1 points. The interval covers the choice of battles and leaves out this variation. Training on many worlds did no better than training on one. Results on new generated worlds and on the held-out Heroes III-style rules were inconclusive.

The VCMI battles used 84 creatures, open ground and three damage spells, without sieges or adventure maps. Of the 9,600 battles in VCMI, 44 reached the limit of 1,500 decisions and scored zero. A first plan was replaced after early training exposed an adapter bug, before any policy finished training or played a test battle. The [observations](../results/transfer.csv) cover every run. No language model was tested.

## Matched frontier study · 13 December 2026

GPT-6.3 Astra, Claude Opus 5.5 and Gemini 4 Neon each played six development tasks once under matched rules, tools and information. All 18 outcomes passed replay verification. The original plan included nine deadline repeats. A budget projection after four games led us to cancel the entire repeat phase. The [observations](../results/frontier.csv) cannot estimate consistency across attempts.

Eight of nine deadline attempts succeeded. The tasks were selected because Astra had previously completed them. We excluded those prior wins. On the combined towns and mines task, Neon held nine of ten mines when time ran out. A daily call limit forced its turn to end on day 19. The same limit applied to all models, and review retained the miss. Both other agents completed the task on day 20.

All nine optimization attempts met their goals. Astra held 117,546 gold, Neon 99,415 and Opus 70,103. Opus and Neon tied at nine days for capture and 18 actions for construction, compared with Astra’s five days and 14 actions. We report each measure separately. The tasks and sample size do not support a general ranking.

Astra used direct access at medium effort. The gateway received high effort requests for Opus and medium for Neon. Applied effort and Neon’s upstream serving path were unobserved.

## Graded pilot

All 24 episodes met their scenario goals and passed replay verification. Four goals required only survival. On the mine objective GPT-6.3 Astra held 11 mines, GPT-5.6 Terra held eight and GPT-5.6 Luna held three. The [pilot outcomes](../results/pilot.csv) apply to this direct-provider study alone.

## Difficulty ladder

GPT-6.3 Astra won 12 of 16 primary games with one attempt each. The study varied geography, economic constraints, combat and combined goals. Four paired controls are excluded from that denominator. In one combat case the agent remained trapped behind guarded exits. No on-time solution was verified for any of the four primary misses in the study, so the misses cannot isolate model weakness.

## Mixed objectives

In a separate four-game pilot Astra completed all four. Both variants requiring mines finished on the last allowed day, day 20. Replication would help distinguish a consistently tight deadline from variation in a single attempt.

## Execution checks

Early development trials used Kaggle Model Proxy. The graded, ladder and mixed studies used direct provider access. Separately, development exports ran on Kaggle’s Harbor executor image. The idle control earned zero and a reference agent succeeded on two test cases. These checks cover execution and binary verification. Graded scoring ran offline. Hosted evaluation and the proposed 200 tasks remain future work.
