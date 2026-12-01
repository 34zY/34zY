import json, os, re
from pathlib import Path
from urllib.request import Request, urlopen

USER = '34zY'
PROJECTS = ['Microsoft-Office-Word-MSHTML-Remote-Code-Execution-Exploit', 'Ping-0f-Death', 'GitHarvest3r', 'CVE-2025-52970', 'Nerv0usR4bbit', 'CVE-2017-6074-DOS']

def fetch_repos():
    repos = []
    page = 1
    while True:
        req = Request(f'https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}', headers={'Authorization': 'Bearer '+os.environ['GITHUB_TOKEN'], 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'})
        with urlopen(req, timeout=30) as response:
            batch = json.load(response)
        repos.extend(batch)
        if len(batch) < 100:
            return repos
        page += 1

def update(svg, repos):
    by_name = {r['name'].lower(): r['stargazers_count'] for r in repos}
    values = [len(repos), sum(by_name.values())] + [by_name[p.lower()] for p in PROJECTS]
    positions = [('466.5','781'), ('616.5','781'), ('630','919'), ('908','919'), ('630','1007'), ('908','1007'), ('630','1095'), ('908','1095')]
    for (x,y), value in zip(positions, values):
        pattern = rf'(<text x="{re.escape(x)}" y="{y}"[^>]*>)\d+(</text>)'
        svg, count = re.subn(pattern, lambda m: m[1]+str(value)+m[2], svg)
        if count != 1:
            raise ValueError(f'Expected one SVG field at {x},{y}; found {count}')
    return svg

if __name__ == '__main__':
    path = Path('profile.svg')
    original = path.read_text(encoding='utf-8')
    updated = update(original, fetch_repos())
    if updated != original:
        path.write_text(updated, encoding='utf-8')
