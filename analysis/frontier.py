"""Exploratory target-based summary for the six matched development tasks only."""
import csv
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / 'results' / 'frontier.csv'
MODELS = ['GPT-6.3 Astra', 'Claude Opus 5.5', 'Gemini 4 Neon']

# Chosen after the study. Only the construction target has a verified witness.
TARGETS = {
    'Gold held': ('higher', 125_000),
    'Capture all towns': ('lower', 4),
    'Build a top dwelling': ('lower', 14),
}

def credit(name, direction, value):
    expected, target = TARGETS[name]
    if direction != expected or value <= 0:
        raise ValueError('Expected the published direction and a positive quantity')
    return min(1.0, value/target if direction == 'higher' else target/value)

def read_results(path=DATA):
    with path.open(newline='') as stream:
        header, *rows = csv.reader(stream)
    if header[4:] != MODELS or len(rows) != 6 or len({r[0] for r in rows}) != 6:
        raise ValueError('Expected six matched objectives and three models')
    return rows

def scores(rows):
    ratios = []
    for row, expected in zip(rows, ['higher','lower','lower'] + ['on time']*3):
        name, _, direction, limit, *values = row
        if len(values) != 3 or direction != expected or bool(limit) != (direction == 'on time'):
            raise ValueError('Invalid task or incomplete observations')
        if limit:
            if any(v != 'miss' and not 1 <= int(v) <= int(limit) for v in values):
                raise ValueError('Invalid deadline result')
            ratios.append([int(v != 'miss') for v in values])
        else:
            ratios.append([credit(name, direction, int(v)) for v in values])
    if len(rows) != 6:
        raise ValueError('Missing or extra tasks')
    return [(model, 100*mean(parts), 100*mean(parts[:3]), sum(parts[3:]))
            for model, *parts in zip(MODELS, *ratios)]

if __name__ == '__main__':
    for name, total, efficiency, wins in scores(read_results()):
        print(f'{name}  {total:.1f}/100  optimization {efficiency:.1f}/100  deadlines {wins}/3')
