#!/usr/bin/env python3
"""Writes assets/cards.json, the list behind "Will it work with my cards?", from the app's own source.

It reads the app repo read only, from the ref already on disk (refs/remotes/origin/main): no fetch, pull, checkout,
stash or worktree. Sources, as the app's Supported cards page uses them:
  - supabase/seed.sql: the app's copy of the production card catalog (`cards`), which the app regenerates after any
    migration that changes catalog data (its own rule, in the file's header).
  - src/lib/supportedCatalog.ts (`readSupportedCatalog`, `supportedRows`): active cards only; a card closed to new
    applicants is hidden only when an open card carries its name.
  - src/components/meridian/cardCatalogCopy.ts: each card's line (`rewardsOnlyMark`, `roleRegisterForSlug`) and the
    issuers' names. A line that begins "Credits" is shown as "Credits tracked"; the rest as "Rewards only".
Run from the site repo root:  python3 docs/site-redesign/tools/cards_from_app.py [path-to-app-repo]
"""
import json, os, re, subprocess, sys, datetime
APP = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/Documents/New project/Yield2')
REF = 'refs/remotes/origin/main'
def show(path):
    return subprocess.run(['git', '-C', APP, 'show', f'{REF}:{path}'], capture_output=True, text=True, check=True).stdout
commit = subprocess.run(['git', '-C', APP, 'rev-parse', '--short', REF], capture_output=True, text=True, check=True).stdout.strip()
when = subprocess.run(['git', '-C', APP, 'log', '-1', '--format=%cI', REF], capture_output=True, text=True, check=True).stdout.strip()
seed = show('supabase/seed.sql')
blk = seed[seed.index('INSERT INTO "public"."cards"'):]
blk = blk[:blk.index(';\n') + 1]
cols = re.search(r'\(([^)]*)\) VALUES', blk).group(1).replace('"', '').split(', ')
rows = []
for m in re.finditer(r"^\t\((.*?)\)(?:,|\s+ON CONFLICT.*)?$", blk + "\n", flags=re.M):
    vals = re.findall(r"'((?:[^']|'')*)'|(\d+)|(true|false|NULL)", m.group(1))
    vals = [a.replace("''", "'") if a or (not b and not c) else (int(b) if b else {'true': True, 'false': False, 'NULL': None}[c]) for a, b, c in vals]
    rows.append(dict(zip(cols, vals)))
active = [r for r in rows if r.get('is_active') is True]
open_names = {r['name'] for r in active if r.get('closed_to_new_applicants') is not True}
listed = [r for r in active if not (r.get('closed_to_new_applicants') is True and r['name'] in open_names)]
copy = show('src/components/meridian/cardCatalogCopy.ts')
rewards_only = set(re.findall(r"'([a-z0-9-]+)'", re.search(r'REWARDS_ONLY_SLUGS[^=]*= new Set\(\[(.*?)\]\)', copy, flags=re.S).group(1)))
registers = dict(re.findall(r"'([a-z0-9-]+)': '([^']+)'", re.search(r'ROLE_REGISTERS[^=]*= \{(.*?)\n\};', copy, flags=re.S).group(1)))
issuers = dict(re.findall(r"(\w+): '([^']+)'", re.search(r'ISSUER_DISPLAY_NAMES[^=]*= \{(.*?)\n\};', copy, flags=re.S).group(1)))
order = ['chase', 'amex', 'citi', 'capital_one', 'bofa', 'wells_fargo', 'discover']
def line(r):
    if r['slug'] in rewards_only: return 'Rewards only'
    reg = registers.get(r['slug']) or ('Credits and windows' if (r.get('annual_fee') or 0) > 0 else 'Rewards profile')
    return 'Credits tracked' if reg.startswith('Credits') else 'Rewards only'
listed.sort(key=lambda r: (order.index(r['issuer']) if r['issuer'] in order else len(order), issuers.get(r['issuer'], r['issuer']), -(r.get('annual_fee') or 0), r['name']))
d = datetime.datetime.fromisoformat(when)
out = {
    'read': f"{d.strftime('%b')} {d.day}, {d.year}",
    'source': f'Kafly/yield-app {REF} {commit}: supabase/seed.sql, as src/lib/supportedCatalog.ts filters it; lines from src/components/meridian/cardCatalogCopy.ts',
    'cards': [{'name': r['name'], 'issuer': issuers.get(r['issuer'], r['issuer']), 'note': line(r), 'key': r['issuer'].replace('_', ' ')} for r in listed],
}
root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
json.dump(out, open(os.path.join(root, 'assets', 'cards.json'), 'w'), indent=1, ensure_ascii=False)
print(len(rows), 'catalog rows,', len(listed), 'listed;', sum(c['note'] == 'Credits tracked' for c in out['cards']), 'with credits tracked; as of', out['read'], 'from', commit)
