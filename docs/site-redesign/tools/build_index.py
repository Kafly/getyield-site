#!/usr/bin/env python3
"""Builds /index.html from index.src.html.

{{fold:mood:mode:fill:width}}  Fold, as the app draws it (fold-moods.json was produced by running the app's own
                                drawing code, src/theme/aura/parts/onboarding/onbFoldSvg.ts, unchanged). Each mood is
                                written once as a symbol and reused; every use is decorative (aria-hidden).
{{slabs}}                       the card's thickness: twelve stacked plates behind the face.
{{ctrl:id:a|b|c}}               a demonstration's sample label, step buttons and replay.
{{arrow}}                       the arrow on buttons and chooser rows.
Run: python3 docs/site-redesign/tools/build_index.py   (from the repo root)
"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, '..', '..', '..'))
F = json.load(open(os.path.join(here, 'fold-moods.json')))
src = open(os.path.join(here, 'index.src.html'), encoding='utf-8').read()
used = {}

def fold(m):
    mood, mode, fill, w = m.group(1), m.group(2), m.group(3), int(m.group(4))
    key = f'{mood}:{mode}:{fill}'
    if key not in F: sys.exit('no drawing for ' + key)
    sid = 'f-' + key.replace(':', '-')
    used[sid] = F[key]
    h = round(w * 1.25)
    return f'<svg width="{w}" height="{h}" viewBox="0 0 140 175" aria-hidden="true" focusable="false"><use href="#{sid}"/></svg>'

def ctrl(m):
    labels = m.group(2).split('|')
    n = len(labels)
    b = ''.join(f'<button class="go" data-go="{i+1}" aria-label="Step {i+1} of {n}: {t}"><span>{i+1}</span></button>' for i, t in enumerate(labels))
    name = {'benefits': 'the bag fee', 'price-drop': 'the price drop', 'bills': 'the bill', 'which-card': 'which card', 'plan': 'the plan', 'quiet': 'the quiet day'}.get(m.group(1), 'this example')
    return f'<div class="ctrl" role="group" aria-label="Steps: {name}">{b}<button class="rp" data-replay aria-describedby="{m.group(1)}-h">Replay</button></div>'

out = re.sub(r'\{\{fold:(\w+):(\w+):(\w+):(\d+)\}\}', fold, src)
out = re.sub(r'\{\{ctrl:([\w-]+):([^}]+)\}\}', ctrl, out)
out = out.replace('{{cards_read}}', json.load(open(os.path.join(root, 'assets', 'cards.json')))['read'])
out = out.replace('{{slabs}}', ''.join(f'<i class="slab" style="--k:{k}"></i>' for k in range(12, 0, -1)))
out = out.replace('{{arrow}}', '<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9h12M10 4l5 5-5 5"/></svg>')
syms = []
for sid, svg in used.items():
    inner = svg[svg.index('>') + 1: svg.rindex('</svg>')]
    syms.append(f'<symbol id="{sid}" viewBox="0 0 140 175" style="overflow:visible">{inner}</symbol>')
out = out.replace('{{sprite}}', '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">' + ''.join(syms) + '</svg>')
if '{{' in out: sys.exit('unfilled placeholder: ' + out[out.index('{{'):out.index('{{') + 40])
if 'Fold' in re.sub(r'<!--.*?-->', '', out): sys.exit('the character is named somewhere on the page')
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html', len(out), 'bytes,', len(used), 'drawings')
