# Heroes-Bench 0.1

Public research companion for [Heroes-Bench](https://heroesbench.com/), a benchmark in testing for long-horizon planning in generated strategy worlds. This tree contains the static website, development findings and curated outcomes from the [18-episode matched frontier study](results/frontier.csv) and [24-episode graded pilot](results/pilot.csv). The engine, playable tasks and replay materials remain private. [VCMI AI](https://github.com/ericmarcos/vcmi-ai) is separate open-source engineering work.

In the earlier graded pilot, three models each attempted eight objectives once on two development seeds. Every scenario passed, but the raw outcomes varied. Four survival gates were easy, two weak references dominated one aggregate comparison and the sample cannot establish a general ranking. See the [method](research/method.md), [experiments](research/experiments.md), [case studies](research/cases.md) and [data dictionary](results/README.md).

## Reproduce the exploratory frontier score and earlier pilot table

From this directory with Python 3.9 or later, run the following commands.

```sh
python3 -B -m unittest discover -s analysis
python3 -B analysis/frontier.py
python3 -B analysis/compare.py
```

The final command prints the site's HTML table. It reproduces arithmetic and presentation only. Independent replay verification requires private materials.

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
