"""Generate light/dark SVG cards from public GitHub repository metadata."""
import os
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]


def fetch_repos(owner, token=''):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'faizlzm-profile', 'X-GitHub-Api-Version': '2022-11-28'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
    repos = []
    page = 1
    while True:
        url = f'https://api.github.com/users/{quote(owner, safe="")}/repos?type=owner&per_page=100&page={page}'
        with urlopen(Request(url, headers=headers), timeout=30) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError('Unexpected GitHub API response')
        repos.extend(r for r in batch if not r.get('private') and not r.get('fork') and r.get('name', '').lower() != owner.lower() and r.get('owner', {}).get('login', '').lower() == owner.lower())
        if len(batch) < 100:
            return repos
        page += 1


def render(repos, theme, stamp):
    bg, fg, muted, border, accent = ('#0F172A','#F8FAFC','#94A3B8','#334155','#38BDF8') if theme == 'dark' else ('#F6F8FA','#0F172A','#475569','#D0D7DE','#2563EB')
    counts = Counter(r['language'] for r in repos if r.get('language'))
    top = sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:4]
    total = sum(counts.values())
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="218" viewBox="0 0 900 218" font-family="Arial,sans-serif"><rect x="1" y="1" width="898" height="216" rx="12" fill="{bg}" stroke="{border}"/>']
    def t(x,y,s,size,color,weight=400):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(s))}</text>')
    t(24,34,'Public GitHub activity',20,fg,700)
    t(480,34,'Primary languages by repository',17,fg,700)
    parts.append(f'<line x1="453" y1="24" x2="453" y2="190" stroke="{border}"/>')
    for x,num,label in [(24,len(repos),'Public repositories'),(173,sum(r.get('stargazers_count',0) for r in repos),'Stars earned'),(315,len(counts),'Languages')]:
        t(x,91,f'{num:,}',29,accent,700); t(x,115,label,12,muted)
    t(24,155,'Owned, non-fork repositories',12,muted)
    t(24,178,f'Updated {stamp} UTC',11,muted)
    if not top:
        t(480,85,'No primary language data available yet.',13,muted)
    for i,(lang,count) in enumerate(top):
        y=65+i*36
        label=lang if len(lang)<=23 else lang[:20]+'…'
        t(480,y,label,12,fg,600);t(807,y,f'{count} / {total}',12,muted)
        parts.append(f'<rect x="480" y="{y+6}" width="386" height="7" rx="3.5" fill="{border}"/><rect x="480" y="{y+6}" width="{386*count/total:.2f}" height="7" rx="3.5" fill="{accent}"/>')
    parts.append('</svg>')
    return ''.join(parts)


def main():
    owner = os.environ.get('GITHUB_OWNER', 'faizlzm')
    repos = fetch_repos(owner, os.environ.get('GITHUB_TOKEN', ''))
    stamp = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    for theme in ('light','dark'):
        target = ROOT / 'assets' / 'activity' / f'stats-{theme}.svg'
        target.write_text(render(repos, theme, stamp), encoding='utf-8')
    print(f'Generated statistics from {len(repos)} public repositories.')


if __name__ == '__main__':
    main()
