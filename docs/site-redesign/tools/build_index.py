#!/usr/bin/env python3
"""Builds /index.html from index.src.html.

{{fold:mood:mode:fill:width}}  The character, as drawn in for-ben/looks/MASCOT/final (SITE-35; copied here under
                                mascot/day and mascot/night, with poses.json). Each place gets its own inline copy, so its
                                ears can swing from rest to the mood's angle and its eyes can blink. Every copy is
                                decorative (aria-hidden), and the page never names the character. `fill` is kept in the
                                placeholder for the record; every pose carries its own three cards.
{{slabs}}                       the card's thickness: twelve stacked plates behind the face.
{{ctrl:id:a|b|c}}               a demonstration's step buttons and replay.
{{arrow}}                       the arrow on buttons and chooser rows.
{{wordmark}}                    the brand's wordmark, lower case "yield", as main set it (SITE-40): Fraunces Italic 600,
                                optical size 100, WONK 1, -0.02em, drawn as an outline (wordmark.svg; OFL-Fraunces.txt).
{{cards_read}}                  the card list's date, from assets/cards.json (built by cards_from_app.py).
Run: python3 docs/site-redesign/tools/build_index.py   (from the repo root)
"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, '..', '..', '..'))
MASCOT = os.path.join(here, 'mascot')
POSES = json.load(open(os.path.join(MASCOT, 'poses.json')))['poses']
src = open(os.path.join(here, 'index.src.html'), encoding='utf-8').read()
count = [0]
EAR_L = re.compile(r'(<g transform="rotate\(-?[\d.]+ 37 124\)"><ellipse[^>]*/></g>)')
EAR_R = re.compile(r'(<g transform="rotate\(-?[\d.]+ 163 124\)"><ellipse[^>]*/></g>)')
CHIP = re.compile(r'<g transform="rotate\(-10 138 199\)">.*?</g>')
BROW = re.compile(r'<path [^>]*stroke-width="4\.4"')


def ear_angle(e):
    # poses.json: 1 perked (40 deg from upright), 0 resting (72), -1 drooped (140)
    return 72 - 32 * e if e >= 0 else 72 + 68 * (-e)


def fold(m):
    mood, mode, _fill, w = m.group(1), m.group(2), m.group(3), int(m.group(4))
    path = os.path.join(MASCOT, mode, mood + '.svg')
    if not os.path.exists(path): sys.exit('no drawing for ' + mood + ' ' + mode)
    svg = open(path, encoding='utf-8').read()
    svg = svg[svg.index('<svg'):].strip()
    count[0] += 1
    n = count[0]
    for i in sorted(set(re.findall(r'id="([^"]+)"', svg)), key=len, reverse=True):
        svg = svg.replace(f'id="{i}"', f'id="{i}-{n}"').replace(f'url(#{i})', f'url(#{i}-{n})')
    el, er = POSES[mood]['ears']
    dl, dr = ear_angle(el) - 72, 72 - ear_angle(er)
    svg = EAR_L.sub(lambda x: f'<g class="ear el" style="--e:{dl:.1f}deg">{x.group(1)}</g>', svg, count=1)
    svg = EAR_R.sub(lambda x: f'<g class="ear er" style="--e:{dr:.1f}deg">{x.group(1)}</g>', svg, count=1)
    chip, brow = CHIP.search(svg), BROW.search(svg)
    if not chip or not brow: sys.exit('cannot find the eyes in ' + path)
    svg = svg[:chip.end()] + '<g class="eyes">' + svg[chip.end():brow.start()] + '</g>' + svg[brow.start():]
    h = round(w * 1.25)
    return re.sub(r'^<svg [^>]*>', f'<svg class="mascot" xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 140 175" overflow="visible" aria-hidden="true" focusable="false">', svg)


def ctrl(m):
    labels = m.group(2).split('|')
    n = len(labels)
    # SITE-44: a thin segment per step (no numbers, no Replay); the button is the thumb-sized tap area around it
    b = ''.join(f'<button type="button" class="seg" data-go="{i+1}" aria-label="Step {i+1} of {n}: {t}"><i class="sbar"><b></b></i></button>' for i, t in enumerate(labels))
    name = {'benefits': 'the bag fee', 'price-drop': 'the price drop', 'bills': 'the bill', 'which-card': 'which card', 'plan': 'the plan', 'quiet': 'the quiet day'}.get(m.group(1), 'this example')
    return f'<div class="ctrl segs" role="group" aria-label="Steps: {name}">{b}</div>'


out = re.sub(r'\{\{fold:(\w+):(\w+):(\w+):(\d+)\}\}', fold, src)
out = re.sub(r'\{\{ctrl:([\w-]+):([^}]+)\}\}', ctrl, out)
out = out.replace('{{cards_read}}', json.load(open(os.path.join(root, 'assets', 'cards.json')))['read'])
out = out.replace('{{slabs}}', ''.join(f'<i class="slab" style="--k:{k}"></i>' for k in range(12, 0, -1)))
out = out.replace('{{wordmark}}', open(os.path.join(here, 'wordmark.svg'), encoding='utf-8').read().strip())  # SITE-40
out = out.replace('{{arrow}}', '<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9h12M10 4l5 5-5 5"/></svg>')
out = out.replace('{{sprite}}\n', '').replace('{{sprite}}', '')
if '{{' in out: sys.exit('unfilled placeholder: ' + out[out.index('{{'):out.index('{{') + 40])
if re.search(r'\bFold\b', re.sub(r'<!--.*?-->', '', out)): sys.exit('the character is named somewhere on the page')
if re.search(r'aria-label="[^"]*character', out): sys.exit('a drawing kept its own label')
if re.search(r'data-replay|>Replay<|class="go" data-go', out): sys.exit('a Replay control or a numbered step is left (SITE-44)')
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html', len(out), 'bytes,', count[0], 'drawings of the character')
