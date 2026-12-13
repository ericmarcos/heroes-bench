"""Validate the development pilot and print its HTML comparison table."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'results' / 'pilot.csv'
MODELS = ('GPT-6.3 Astra', 'GPT-5.6 Terra', 'GPT-5.6 Luna')
OBJECTIVES = {
    'Gold held': ('gold', 'higher'),
    'Land explored': ('tiles', 'higher'),
    'Mines held': ('mines', 'higher'),
    'Battles won': ('victories', 'higher'),
    'Capture all towns quickly': ('days', 'lower'),
    'Build top dwelling': ('actions', 'lower'),
    'Capture towns with fewer wins': ('victories', 'lower'),
    'Reach hero level 7': ('days', 'lower'),
}

def validated(path=DATA):
    values = {}
    with Path(path).open(encoding='utf8', newline='') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != 'objective model value unit better scenario_success replay_verified'.split():
            raise ValueError('Unexpected columns')
        for row in reader:
            name, model = key = row['objective'], row['model']
            if key in values:
                raise ValueError('Duplicate result')
            if model not in MODELS or OBJECTIVES.get(name) != (row['unit'], row['better']):
                raise ValueError('Unknown model, objective, unit or direction')
            if None in row or row['scenario_success'] != 'true' or row['replay_verified'] != 'true':
                raise ValueError('Expected a verified success')
            if not (row['value'] or '').isdecimal():
                raise ValueError('Expected a nonnegative integer')
            values[key] = int(row['value'])
    if len(values) != len(MODELS) * len(OBJECTIVES):
        raise ValueError('Incomplete coverage')
    return values

def capture_days(path=DATA):
    values = validated(path)
    return [(model, values['Capture all towns quickly', model]) for model in MODELS]

def table(path=DATA):
    values = validated(path)
    out = [f'<table><caption>Raw outcomes · {len(values)} verified completions</caption><thead><tr><th scope="col">Objective</th>']
    for model in MODELS:
        version, label = model.split()
        out.append(f'<th scope="col"><small>{version}</small>{label}</th>')
    out.append('</tr></thead><tbody>')
    for name, (unit, direction) in OBJECTIVES.items():
        out.append(f'<tr><th scope="row">{name}<small>{unit} · {direction} is better</small></th>')
        out.extend(f'<td>{values[name, model]:,}</td>' for model in MODELS)
        out.append('</tr>')
    return '\n'.join(out + ['</tbody></table>'])

if __name__ == '__main__':
    print(table())
