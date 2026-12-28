# Heroes-Bench 0.2

Public research companion for [Heroes-Bench](https://heroesbench.com/), a benchmark in testing for long-horizon planning in generated strategy worlds. This tree contains the static website, development findings and curated outcomes from the [18-episode matched frontier study](results/frontier.csv), [24-episode graded pilot](results/pilot.csv) and [battle transfer study](results/transfer.csv). The engine, playable tasks and replay materials remain private. [VCMI AI](https://github.com/ericmarcos/vcmi-ai) is separate open-source engineering work.

## What’s new in 0.2

- **Games between models.** Two nine-game Arena tournaments with [frontier](site/posts/arena-pilot.md) and [open-weight](site/posts/open-weights.md) models.
- **Battle transfer.** A small policy trained only on generated battles raised its win rate against VCMI’s battle AI from 41.9% to 47.6%. The gain varied widely between training runs. See the [article](site/posts/transfer.md).
- **Engine.** Teams, up to eight players, fuller siege rules and standalone battles.

The frontier study and graded pilot are 0.1 results. The information and tools given to models have changed since, so their scores are not directly comparable with future runs.

## Earlier findings

In the earlier graded pilot, three models each attempted eight objectives once on two development seeds. Every scenario passed, but the raw outcomes varied. Four survival gates were easy, two weak references dominated one aggregate comparison and the sample cannot establish a general ranking. See the [method](research/method.md), [experiments](research/experiments.md), [case studies](research/cases.md) and [data dictionary](results/README.md).

## Reproduce the published tables

From this directory with Python 3.9 or later, run the following commands.

```sh
python3 -B -m unittest discover -s analysis
python3 -B analysis/frontier.py
python3 -B analysis/compare.py
python3 -B analysis/transfer.py
```

The last two commands print the site's HTML tables. Add `--chart` to the final one for its figure. They reproduce arithmetic and presentation only. Independent replay verification requires private materials.

## Build and preview

Keep the whole checkout available. The static build uses the Python standard library and reads the sibling results and analysis directories. Browser tests use Node 22 or later, npm and Playwright Chromium. Skip the browser install when the matching version is cached.

```sh
cd site
npm ci
npx playwright install chromium
npm test
npm run build
npm run preview
```

Open [the local preview](http://127.0.0.1:4173/). Static hosts should serve only `site/dist/`. The explicit file exceptions in `.gitignore` define the source allowlist. Review any change to that list and the build outputs before publishing an update.

## VCMI AI player guide

The static build includes [/vcmi-ai/](https://heroesbench.com/vcmi-ai/) and [the reference](https://heroesbench.com/vcmi-ai/docs/). Serve directory indexes and keep the trailing slash redirects. Both pages work without JavaScript. Live download links use the public GitHub releases API. Allow connections to api.github.com and click-to-play frames from www.youtube-nocookie.com if the host uses a content security policy.

The package names in site/vcmi-ai/guide.js match the fork’s CI/ai_release.py. A stable release takes priority over previews for each platform. Only uploaded packages with SHA256SUMS appear. The GitHub link stays available if GitHub limits requests. Set TUTORIAL_ID in site/vcmi_ai.py once the tutorial is public. Until then the page offers a full match.

To update the reference, run the following from site with a local checkout of the fork and an available release tag or commit. Review changes in vcmi-ai/options.json and update the hand-written UI instructions and examples in vcmi-ai/docs.html. The site build itself requires no GitHub credentials or fork checkout.

```sh
python3 -B vcmi-ai/sync.py /path/to/vcmi-ai origin/develop
npm test
```
