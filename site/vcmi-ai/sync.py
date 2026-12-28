"""Refresh the checked-in reference from a committed version of the fork."""
import argparse
import json
from pathlib import Path
import re
import subprocess


def snapshot(repo, ref):
    def git(*args):
        return subprocess.check_output(['git', '-C', repo, *args], text=True)
    sha = git('rev-parse', '--verify', ref + '^{commit}').strip()
    config = git('show', sha + ':lib/ai/AiConfig.cpp')
    client = git('show', sha + ':clientapp/EntryPoint.cpp')
    settings = []
    block = config.split('static const std::vector<SettingDefinition> list = {', 1)[1].split('};', 1)[0]
    for line in block.strip().splitlines():
        # The initializer is a flat list of C++ strings and a boolean.
        row = json.loads('[' + line.strip().rstrip(',')[1:-1] + ']')
        env, flag, indirect, key, default, secret, help_text = row
        if not isinstance(secret, bool) or not isinstance(default, str) or (secret and default):
            raise ValueError(f'Unexpected setting definition for {env}')
        settings.append(dict(env=env, flag=flag, indirect=indirect, key=key,
                             secret=secret, default=default, help=help_text))
    flags = {}
    pattern = r'^\s*\("([\w-]+)(?:,\w)?", (?:po::value<.*?>\(\), )?"(.*)"\)[;]?\s*$'
    for name, description in re.findall(pattern, client, re.M):
        flags[name] = description
    ai_block = client.split('aiOpts.add_options()', 1)[1].split(');', 1)[0]
    names = re.findall(r'\("([\w-]+)",', ai_block)
    mapped = {s[k] for s in settings for k in ('flag', 'indirect') if s[k]}
    if not names or not mapped.issubset(names) or not set(names).issubset(flags):
        raise ValueError('Check AiConfig and client option syntax before syncing')
    extras = ['battle', 'battle-seed', 'headless', 'onlyAI', 'testmap', 'testsave',
              'spectate', 'spectate-ignore-hero', 'spectate-hero-speed', 'spectate-battle-speed',
              'spectate-skip-battle', 'spectate-skip-battle-result']
    return dict(commit=sha, settings=settings,
                flags={n: flags[n] for n in names + extras if n not in mapped})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository')
    parser.add_argument('ref', help='Release tag or reviewed Git commit')
    args = parser.parse_args()
    data = snapshot(args.repository, args.ref)
    Path(__file__).with_name('options.json').write_text(json.dumps(data, indent=2) + '\n')
