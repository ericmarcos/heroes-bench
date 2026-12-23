"""Validate the battle transfer results, print the article's table and draw its chart."""
import csv
import sys
from html import escape
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'results' / 'transfer.csv'
FIELDS = 'test opponent training run battles points change_low change_high'.split()
TESTS = {
    'vcmi': ('VCMI', 'against its own battle AI'),
    'same_battles': ('Same battles, our engine', 'against our battle AI'),
    'new_worlds': ('New generated worlds', 'against our battle AI'),
    'reference_rules': ('Heroes III-style rules', 'against our battle AI'),
}
OPPONENTS = ('built_in_ai', 'starting_policy')
TRAINING = ('broad', 'narrow', 'reverse')
RUNS = ('1', '2', '3')


def read_results(path=DATA):
    """Return {(test, opponent, training, run): (win rate, change, low, high)} in percent and points."""
    raw = {}
    with Path(path).open(encoding='utf8', newline='') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError('Unexpected columns')
        for row in reader:
            key = tuple(row[f] for f in FIELDS[:4])
            if key in raw:
                raise ValueError('Duplicate result')
            raw[key] = row
    expected = {(t, o, *arm) for t in TESTS for o in OPPONENTS
                for arm in [('none', 'start')] + [(a, r) for a in TRAINING for r in RUNS + ('all',)]}
    if set(raw) != expected:
        raise ValueError('Incomplete coverage')
    out = {}
    for key, row in raw.items():
        test, opponent, training, run = key
        points, battles = float(row['points']), int(row['battles'])
        if battles != (1440 if run == 'all' else 480) or not 0 <= points <= battles:
            raise ValueError('Invalid count')
        if run == 'all' and points != sum(float(raw[test, opponent, training, r]['points']) for r in RUNS):
            raise ValueError('Runs do not add up')
        rate = 100 * points / battles
        if training == 'none':
            out[key] = (rate, None, None, None)
            continue
        start = raw[test, opponent, 'none', 'start']
        change = rate - 100 * float(start['points']) / int(start['battles'])
        low, high = float(row['change_low']), float(row['change_high'])
        if not low <= change <= high:
            raise ValueError('Change outside its interval')
        out[key] = (rate, change, low, high)
    return out


def signed(value):
    return f'{value:+.1f}'.replace('-', '−')


def table(path=DATA):
    results = read_results(path)
    out = []
    for test, (name, _) in TESTS.items():
        before = results[test, 'built_in_ai', 'none', 'start'][0]
        after, change, low, high = results[test, 'built_in_ai', 'broad', 'all']
        out.append(f'<tr><th scope="row">{name}</th><td>{before:.1f}%</td><td>{after:.1f}%</td>'
                   f'<td>{signed(change)}</td><td>{signed(low)} to {signed(high)}</td></tr>')
    return '\n'.join(out)


def chart(path=DATA):
    """Dots are training runs, the bar and square their mean with its interval."""
    results = read_results(path)
    ink, gray, teal = '#192b33', '#51626c', '#12645c'
    left, right, low_end, high_end = 372, 770, -6, 10
    items = []

    def x(value):
        return round(left + (value - low_end) / (high_end - low_end) * (right - left), 1)

    def text(at, y, value, size, color=ink, bold=False, anchor='start'):
        items.append(f'<text x="{at}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                     f'font-weight="{700 if bold else 400}" fill="{color}">{escape(value)}</text>')

    text(32, 36, 'HEROES-BENCH   /   BATTLE TRANSFER', 17, gray, True)
    text(32, 83, 'Change in win rate after training', 33, ink, True)
    text(32, 118, 'Percentage points. Trained only on generated Heroes-Bench battles.', 19, gray)
    for tick in (-5, 0, 5, 10):
        items.append(f'<line x1="{x(tick)}" y1="146" x2="{x(tick)}" y2="446" stroke="{gray if tick == 0 else "#d9d7ca"}" '
                     f'stroke-width="{2 if tick == 0 else 1}"/>')
        text(x(tick), 472, signed(tick).replace('.0', '') if tick else '0', 18, gray, anchor='middle')
    for i, (test, (name, note)) in enumerate(TESTS.items()):
        y = 184 + 74 * i
        _, change, low, high = results[test, 'built_in_ai', 'broad', 'all']
        text(32, y - 1, name, 22, ink, True)
        text(32, y + 22, note, 17, gray)
        items.append(f'<line x1="{x(low)}" y1="{y}" x2="{x(high)}" y2="{y}" stroke="{teal}" stroke-width="5" stroke-linecap="round"/>')
        items.append(f'<rect x="{x(change) - 8}" y="{y - 8}" width="16" height="16" rx="2" fill="{teal}" stroke="#faf8ef" stroke-width="2"/>')
        for run in RUNS:
            value = results[test, 'built_in_ai', 'broad', run][1]
            items.append(f'<circle cx="{x(value)}" cy="{y + 22}" r="5.5" fill="#faf8ef" stroke="{teal}" stroke-width="2.5"/>')
        text(868, y + 8, signed(change), 26, ink, True, 'end')
    items.append(f'<rect x="32" y="503" width="16" height="16" rx="2" fill="{teal}"/>')
    text(58, 518, 'Mean of three runs, with 95% interval', 18, gray)
    items.append(f'<circle cx="424" cy="511" r="5.5" fill="#faf8ef" stroke="{teal}" stroke-width="2.5"/>')
    text(440, 518, 'One training run', 18, gray)
    head = ('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="544" viewBox="0 0 900 544" '
            'font-family="Arial, sans-serif" role="img"><title>Change in win rate after training</title>'
            '<desc>Mean change and 95% interval on four tests, with each of the three training runs.</desc>'
            '<rect width="100%" height="100%" fill="#faf8ef"/>')
    return '\n'.join([head, *items, '</svg>']) + '\n'


if __name__ == '__main__':
    print(chart() if sys.argv[1:] == ['--chart'] else table())
