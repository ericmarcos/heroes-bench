"""Generate a static site from explicitly selected public inputs."""
from datetime import date
from html import escape
import sys
from hashlib import sha256
import shutil
from pathlib import Path
from string import Template
from md import parse_post, render_markdown
from panorama import png
from vcmi_ai import build_vcmi


here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root / 'analysis'))
from compare import table
from transfer import chart as transfer_chart
from frontier import MODELS, TARGETS, credit, read_results, scores

REASONING = {
    "GPT-6.3 Astra": "Medium reasoning",
    "Claude Opus 5.5": "High reasoning",
    "Gemini 4 Neon": "Medium reasoning",
}


def overview(rows):
    bars, breakdown = [], []
    for name, total, efficiency, wins in scores(rows):
        bars.append(f'<div class="score"><div><strong>{name}</strong><small>{REASONING[name]}</small></div>'
                    f'<span aria-hidden="true"><i style="width:{total:.3f}%"></i></span>'
                    f'<b>{total:.1f}</b></div>')
        breakdown.append(f'<tr><th scope="row">{name}</th><td>{efficiency:.1f}</td>'
                         f'<td>{wins} / 3</td></tr>')
    return ''.join(bars), ''.join(breakdown)


def frontier_chart(rows):
    """Each row has its own unit. Deadline cells show finish days or a miss."""
    chart = ['<table class="frontier" aria-label="Matched results by model and objective">',
             '<thead><tr><th scope="col">Objective</th>']
    chart.extend(f'<th scope="col">{model}</th>' for model in MODELS)
    chart.append('</tr></thead>')
    for i, (name, unit, direction, limit, *values) in enumerate(rows):
        if len(values) != 3 or bool(limit) != (i >= 3):
            raise ValueError('Incomplete frontier comparison')
        if i in (0,3):
            title = 'Deadline tasks · finishing day' if limit else 'Optimization tasks · raw outcomes'
            chart.append(f'<tbody><tr><th colspan="4" scope="rowgroup">{title}</th></tr>')
        hint = f'Due day {int(limit)}' if limit else f'Target {TARGETS[name][1]:,} {escape(unit)}'
        chart.append(f'<tr><th scope="row">{escape(name)}<small>{hint}</small></th>')
        for value in values:
            if limit:
                if value == 'miss':
                    chart.append('<td class="miss">Missed</td>')
                elif 1 <= int(value) <= int(limit):
                    chart.append(f'<td>Day {int(value)}</td>')
                else:
                    raise ValueError('Invalid finish day')
            else:
                width = credit(name, direction, int(value))
                chart.append(f'<td>{int(value):,}<span aria-hidden="true"><i style="width:{width:.2%}"></i></span></td>')
        chart.append('</tr>')
        if i in (2,5):
            chart.append('</tbody>')
    return ''.join(chart) + '</table>'




roadmap = {
    'roadmap_new': ('Built', 'badge-built', [
        ('HeroesBench Arena', 'Two nine-game tournaments, each with three models sharing a map, rotated starting positions and replay checks.'),
        ('Battle transfer study', 'A policy trained on generated battles and tested in VCMI, with the question and success rule fixed before training.'),
        ('Teams and larger games', 'Up to eight players, with optional alliances that can share vision and resources.'),
        ('Standalone battles and shared environment', 'Battles without a map, and one interface for training and testing battle policies in both engines.'),
    ]),
    'roadmap_built': ('Built', 'badge-built', [
        ('Procedural strategy engine', 'Standalone turn-based engine generating factions, creature rosters, building prerequisites, resources, maps and fog of war.'),
        ('Multi-provider evaluation harness', 'Matched tool-use loop with fresh episode context, per-turn caps, spend tracking and automated run audits.'),
        ('Deterministic replay verifier', 'Regenerates any world and replays recorded actions headless on CPU to verify both wins and losses across all pilot and frontier runs.'),
        ('Harbor container export (smoke-verified)', 'Exported development tasks pass idle (0) and reference (1) controls on Kaggle’s Harbor executor image, emitting standard reward artifacts.'),
        ('Development pilots & scoring diagnostics', 'Matched 18-episode frontier study, 24-episode graded pilot, 16-task difficulty ladder and menu interface-sensitivity audit.'),
    ]),
    'roadmap_next': ('Next', 'badge-next', [
        ('200-task release split', '20 public demonstrations, 40 restricted evaluation tasks and 140 private holdouts across five families on disjoint seeds, each deadline gated by a verified on-time solution.'),
        ('Graded Harbor verifier & calibrated scoring', 'Pre-registered continuous metrics integrated into the container verifier, replacing offline-only pilot scoring and weak references.'),
        ('Multi-model baseline suite & repeat trials', 'Repeated runs across frontier providers with cost, latency and trajectory audits powering an official validated leaderboard.'),
        ('Adversarial & multi-agent tasks', 'Active opponents contesting mines, routes and timing windows in calibrated tasks, building on the Arena tournaments.'),
        ('Hosted public play & replay explorer', 'Browser play for the 20 public challenges, turn-by-turn decision replay inspection and human baseline submissions.'),
        ('Developer onboarding', 'Agent SDK, example agent and Harbor access, subject to partner terms.'),
    ]),
    'roadmap_later': ('Later', 'badge-later', [
        ('Scheduled holdout refresh', 'Deterministic generation and verification of fresh private worlds to keep scored worlds unseen as models improve.'),
        ('Cross-domain transfer studies', 'Paired evaluations testing whether strategic planning in generated worlds predicts performance on independent scheduling and budgeting tasks.'),
        ('Hosted development API & full task catalog', 'Remote evaluation endpoint and browsable catalog of objectives and evaluation criteria.'),
    ]),
}
families = {
    'Resource allocation':['Choose between saving and spending','Compare payback times','Balance competing demands','Shift investments after a setback'],
    'Construction dependencies':['Spot a prerequisite','Order a chain of builds','Budget across branching paths','Recover from a missing resource'],
    'Exploration and routing':['Find a nearby target','Weigh a shortcut against a detour','Scout around blocked routes','Revise a route as distant terrain comes into view'],
    'Coordinated objectives':['Track two goals','Divide work between heroes','Time a handoff','Resolve conflicts between several deadlines'],
    'Transfer to larger worlds':['Reuse a familiar plan in a new place','Adapt to longer journeys','Revise assumptions about supply','Coordinate across unfamiliar regions with limited visibility']
}
fields = {}
for key, (label, cls, items) in roadmap.items():
    rows_html = ''.join(
        f'<li><strong>{escape(title)}</strong> <span class="{cls}">{label}</span><small>{escape(note)}</small></li>'
        for title, note in items
    )
    fields[key] = f'<ul class="planned">{rows_html}</ul>'
rows = read_results()
fields['scores'], fields['breakdown'] = overview(rows)
fields.update(frontier=frontier_chart(rows), table=table(),
    families=''.join(f'<details><summary>{title}</summary><ol>'+''.join(f'<li>{step}</li>' for step in steps)+'</ol></details>' for title,steps in families.items()))
fields['css_version'] = sha256((here/'style.css').read_bytes()).hexdigest()[:12]
out = here/'dist'
if out.exists():
    shutil.rmtree(out)
out.mkdir()
(out/'valley.png').write_bytes(png())
(out/'valley-loop.png').write_bytes(png(animated=True))
(out/'index.html').write_text(Template((here/'index.html').read_text()).substitute(fields))

posts = []
for source in sorted((here/'posts').glob('*.md')):
    meta, markdown_body = parse_post(source.read_text())
    share = {key: meta[key] for key in ('image', 'image_alt') if key in meta}
    posts.append((source.stem, meta['date'], meta['title'], meta['summary'], render_markdown(markdown_body), share))
posts.sort(key=lambda post: (post[1], post[0]), reverse=True)
journal = Template((here/'blog.html').read_text())
def write_page(page, title, description, content, back='', kind='website',
               image='share-heroes-bench.jpg', image_alt='Heroes-Bench, above a pixel-art valley with a castle'):
    (out/page).write_text(journal.substitute(page=page, title=escape(title),
        description=escape(description), content=content, back=back, kind=kind,
        image=escape(image), image_alt=escape(image_alt), css_version=fields['css_version']))

entries = []
back = '<a href="blog.html">← All posts</a>'
for slug, day, title, summary, body, share in posts:
    page = slug + '.html'
    stamp = f'<time datetime="{day}">{date.fromisoformat(day).strftime("%b %d, %Y").replace(" 0", " ")}</time>'
    entries.append(f'<li><div>{stamp}</div><div><h2><a href="{page}">{escape(title)}</a></h2>'
                   f'<p>{escape(summary)}</p></div></li>')
    write_page(page, title, summary, f'<article>{back}<div class="byline">{stamp} · Eric Marcos</div>'
               f'<h1>{escape(title)}</h1>{body}</article>', back, kind='article', **share)
write_page('blog.html', 'Blog', 'Research notes on strategy games and evaluating AI agents.',
           '<h1>Blog</h1><ol class="entries">' + ''.join(entries) + '</ol>')
(out/'blog-assets').mkdir()
for screenshot in [
    'vcmi-opponents.png', 'vcmi-battle.png',
    'duel-army.svg', 'duel-battle.webp', 'duel-maps.svg', 'duel-tokens.svg', 'duel-turn.webp',
    'share-heroes-bench.jpg', 'share-opus-vs-astra.jpg',
    'open-actions.svg', 'open-finishes.svg', 'open-leaderboard.svg', 'open-mines.svg',
    'arena-finishes.svg', 'arena-leaderboard.svg', 'arena-limits.svg', 'arena-spend.svg', 'arena-towns.svg',
]:
    shutil.copyfile(here/'blog-assets'/screenshot, out/'blog-assets'/screenshot)
(out/'blog-assets'/'transfer-gains.svg').write_text(transfer_chart(), encoding='utf8')
# Select motion in HTML, since embedded SVGs may miss OS preference changes.
rider = (here/'traveler.svg').read_text()
start = rider.index('<style id="animation">')
end = rider.index('</style>', start) + len('</style>')
(out/'traveler.svg').write_text(rider[:start]+rider[end:])
(out/'traveler-loop.svg').write_text(rider)
for file in ['style.css','tower.svg']:
    shutil.copyfile(here/file,out/file)

build_vcmi(here, out)
