"""Build the player guide without requiring a network connection or a game checkout."""
from hashlib import sha256
from html import escape
import json
import re
from string import Template

TUTORIAL_ID = None  # Set to the public YouTube tutorial ID when it is available.
MATCH_ID = '0NjhHcRSdpg'

# Clarify terse client help and special cases the default values cannot express.
HELP = {
    'ai-max-cost-usd': 'Shared API budget per game in US dollars. Zero blocks API spending.',
    'ai-max-turn-cost-usd': 'Optional per-turn budget in US dollars. Zero disables this extra cap.',
    'testmap': 'Start a game on a map resource, for example Maps/Barbarian Breakout.',
    'testsave': 'Start from a saved game resource, for example Saves/ai-test.',
    'ai-max-subscription-calls': 'Calls shared by all subscription players per game. Zero removes the local cap.',
    'ai-call-timeout': 'Seconds per model call. Codex uses 120 seconds by default.',
    'ai-battles': 'auto uses BattleAI. model asks the model. Unset chooses auto for chat and model for decisions.',
    'ai-router-key': 'Router key. Use the indirect flag instead to keep keys out of history and process lists.',
    'ai-check': 'Print effective settings, provider checks and model IDs, then exit.',
    'opponent': 'Assign COLOR=ID to a computer player. Repeat for more opponents. See opponent IDs above.',
    'ai-env-file': 'Read KEY=VALUE lines from a file. Also set by VCMI_AI_ENV_FILE or envFile in settings.',
    'spectate-ignore-hero': 'Keep the adventure map camera still instead of following heroes.',
}


def reference(data):
    entries = []
    for item in data['settings']:
        flag = item['flag']
        names = [f'--{flag}'] if flag else []
        if item['indirect']:
            names.append('--' + item['indirect'] + ' NAME')
        names.append(item['env'])
        if item['key']:
            names.append('ai.modelOpponents.' + item['key'])
        default = item['default'] or 'unset'
        entries.append((flag or item['env'], names, HELP.get(flag, item['help']), default))
    for flag, text in data['flags'].items():
        entries.append((flag, ['--' + flag], HELP.get(flag, text), None))

    for anchor, names, text, default in entries:
        codes = ''.join(f'<code>{escape(name)}</code>' for name in names)
        note = f'<small>Default <code>{escape(default)}</code></small>' if default is not None else ''
        yield (f'<div id="{escape(anchor)}"><dt>{codes}</dt>'
               f'<dd>{escape(text)} {note}</dd></div>')


def build_vcmi(here, out):
    src = here / 'vcmi-ai'
    target = out / 'vcmi-ai'
    (target / 'docs').mkdir(parents=True, exist_ok=True)
    digest = sha256()
    for name in ('guide.css', 'guide.js'):
        content = (src / name).read_bytes()
        digest.update(content)
        (target / name).write_bytes(content)
    shell = Template((src / 'page.html').read_text())

    def render(folder, title, description, body):
        path = '/' + folder.relative_to(out).as_posix() + '/'
        html = shell.substitute(title=escape(title), description=escape(description), path=path,
                                version=digest.hexdigest()[:10], body=body)
        (folder / 'index.html').write_text(html)

    video = TUTORIAL_ID or MATCH_ID
    if not re.fullmatch('[a-zA-Z0-9_-]{11}', video):
        raise ValueError('Expected a YouTube video ID')
    landing = Template((src / 'index.html').read_text()).substitute(
        watch='Watch the tutorial' if TUTORIAL_ID else 'Watch a match',
        video_title='Set up VCMI AI on Mac' if TUTORIAL_ID else 'A full game against GPT',
        video_text='Follow the installation and play your first turn on macOS.' if TUTORIAL_ID else
                   'See how GPT plays a full Heroes III map against a human player.',
        video_id=video)
    render(target, 'VCMI AI — Play Heroes III against ChatGPT and Claude',
           'Download the VCMI AI fork, bring your Heroes III files and set up a model opponent on Mac, Windows or Linux.', landing)
    data = json.loads((src / 'options.json').read_text())
    docs = (src / 'docs.html').read_text().replace('@OPTIONS@', '\n'.join(reference(data)))
    docs = docs.replace('@COMMIT@', data['commit']).replace('@SHORT@', data['commit'][:8])
    render(target / 'docs', 'VCMI AI documentation',
           'Choose opponents, understand usage limits, run Battle Lab and look up VCMI AI command-line options.', docs)
