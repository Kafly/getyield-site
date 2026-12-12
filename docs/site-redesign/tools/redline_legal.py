#!/usr/bin/env python3
# YLD-SITE SITE-47: the redline of the two legal pages, today's text against the branch's, for Ben's and counsel's read.
#   python3 redline_legal.py OUT_DIR [BASE_REF]
# BASE_REF (default main) is the git ref whose privacy.html and terms.html are "today's text". The branch's files in the
# working tree are the new text. Writes OUT_DIR/privacy.html and OUT_DIR/terms.html. Struck red: removed. Underlined
# green: added. A link's address is shown after its words, so a change of link form shows too.
import difflib, html, pathlib, re, subprocess, sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[3]


class Blocks(HTMLParser):
    KEEP = {'h1', 'h2', 'h3', 'li', 'p'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.cur, self.kind, self.on, self.cls = [], [], None, False, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'div' and a.get('class') == 'legal-head':
            self.on = True
        if tag == 'footer':
            self.on = False
        if not self.on:
            return
        if tag not in ('br', 'img', 'hr', 'input', 'meta', 'link'):
            self.cls.append(a.get('class') or '')
        if tag in self.KEEP and self.kind is None:
            self.kind, self.cur = ('sum' if any('summary' in c for c in self.cls) and tag == 'p' else tag), []
        elif tag == 'span' and a.get('class') == 'lab' and self.kind is None:
            self.kind, self.cur = 'meta', []
        elif tag == 'a' and self.kind is None and a.get('href', '').startswith('#s'):
            self.kind, self.cur = 'toc', []
        elif tag == 'a' and self.kind is not None:
            self.href = a.get('href', '')
        elif tag == 'span' and a.get('class') == 'n' and self.kind == 'h2':
            pass

    def handle_endtag(self, tag):
        if not self.on:
            return
        if self.cls:
            self.cls.pop()
        if tag == 'a' and self.kind not in (None, 'toc') and getattr(self, 'href', None):
            self.cur.append(f' ‹{self.href}›')
            self.href = None
        end = {'meta': 'span', 'toc': 'a', 'sum': 'p'}.get(self.kind, self.kind)
        if self.kind and tag == end:
            text = re.sub(r'\s+', ' ', ''.join(self.cur)).strip()
            if self.kind == 'h2':
                text = re.sub(r'^(\d\d)', r'\1 ', text)
            if text:
                self.out.append((self.kind, text))
            self.kind = None

    def handle_data(self, data):
        if self.on and self.kind:
            self.cur.append(data)


def blocks(src: str):
    p = Blocks()
    p.feed(src)
    return p.out


def words(s):
    return re.findall(r'\S+\s*', s)


STOP = set('a an and are as at be by for from if in is it its of on or our so that the their them this to we what when '
           'which with you your yield yield\'s not do does'.split())


def content(s):
    return [w for w in re.findall(r"[a-z0-9']+", s.lower()) if w not in STOP]


def wdiff(a, b):
    A, B = words(a), words(b)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        x, y = html.escape(''.join(A[i1:i2])), html.escape(''.join(B[j1:j2]))
        if op == 'equal':
            out.append(x)
        if op in ('delete', 'replace'):
            out.append(f'<del>{x}</del>')
        if op in ('insert', 'replace'):
            out.append(f'<ins>{y}</ins>')
    return ''.join(out)


def ratio(a, b):
    return difflib.SequenceMatcher(None, content(a), content(b), autojunk=False).ratio()


def kept(a, b):
    """the share of the new block's words that survive from the old one"""
    m = difflib.SequenceMatcher(None, words(a), words(b), autojunk=False)
    return sum(x.size for x in m.get_matching_blocks()) / max(1, len(words(b)))


def align(O, N, floor=0.5):
    """the monotonic pairing of old and new blocks with the largest total likeness (pairs under floor are not pairs)"""
    n, m = len(O), len(N)
    sim = [[(ratio(O[i][1], N[j][1]) if O[i][0] == N[j][0] or {O[i][0], N[j][0]} <= {'li', 'p'} else 0.0)
            for j in range(m)] for i in range(n)]
    best = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            pair = sim[i][j] + best[i + 1][j + 1] if sim[i][j] >= floor else -1
            best[i][j] = max(best[i + 1][j], best[i][j + 1], pair)
    pairs, i, j = [], 0, 0
    while i < n and j < m:
        if sim[i][j] >= floor and abs(best[i][j] - (sim[i][j] + best[i + 1][j + 1])) < 1e-9:
            pairs.append((i, j)); i += 1; j += 1
        elif best[i][j] == best[i + 1][j]:
            i += 1
        else:
            j += 1
    return pairs


def row(kind, inner, state=''):
    return f'<div class="b {kind} {state}">{inner}</div>'


def redline(old, new):
    out = []
    key = lambda b: b[0] + '\x00' + b[1]
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [key(b) for b in old], [key(b) for b in new],
                                                     autojunk=False).get_opcodes():
        if op == 'equal':
            out += [row(k, html.escape(t)) for k, t in new[j1:j2]]
            continue
        O, N = old[i1:i2], new[j1:j2]
        oi = 0
        pairs = dict((j, i) for i, j in align(O, N))
        for j, (k, t) in enumerate(N):
            if j in pairs:
                i = pairs[j]
                out += [row(ok, f'<del>{html.escape(ot)}</del>', 'gone') for ok, ot in O[oi:i]]
                if kept(O[i][1], t) >= 0.4:
                    out.append(row(k, wdiff(O[i][1], t), 'changed'))
                else:
                    out.append(row(O[i][0], f'<del>{html.escape(O[i][1])}</del>', 'gone'))
                    out.append(row(k, f'<ins>{html.escape(t)}</ins>', 'new'))
                oi = i + 1
            else:
                out.append(row(k, f'<ins>{html.escape(t)}</ins>', 'new'))
        out += [row(ok, f'<del>{html.escape(ot)}</del>', 'gone') for ok, ot in O[oi:]]
    return out


CSS = """
body{margin:0;background:#fbfaf6;color:#1d2330;font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
.wrap{max-width:820px;margin:0 auto;padding:28px 20px 80px}
.note{background:#fff;border:1px solid #e3ded2;border-radius:10px;padding:14px 16px;font-size:14px;margin-bottom:26px}
.note a{color:#1d2330}
.b{margin:6px 0;overflow-wrap:anywhere}
code{overflow-wrap:anywhere}
.b.h1{font-size:30px;font-weight:700;margin:8px 0 4px}
.b.meta,.b.toc{font-size:13px;color:#5b6170;margin:2px 0}
.b.toc{padding-left:12px}
.b.sum{background:#fff6dd;border-radius:8px;padding:12px 14px;margin:18px 0}
.b.h2{font-size:21px;font-weight:700;margin:30px 0 6px;border-top:1px solid #e3ded2;padding-top:18px}
.b.h3{font-size:16px;font-weight:700;margin:16px 0 4px}
.b.li{padding-left:18px;position:relative}
.b.li:before{content:"\\2022";position:absolute;left:4px;color:#8a8f9c}
del{background:#fde2e2;color:#9b1c1c;text-decoration:line-through;text-decoration-thickness:1.5px}
ins{background:#dcf5e3;color:#14532d;text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:2px}
.key{display:inline-block;margin-right:14px}
"""


def page(name, title, base, old, new):
    rows = redline(old, new)
    other = 'terms' if name == 'privacy' else 'privacy'
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Redline: {title} · Yield (SITE-47, not for main)</title><style>{CSS}</style></head>
<body><div class="wrap">
<div class="note"><b>Redline, {title}.</b> Today's text (getyield.io, which is <code>{base}</code>) against the branch
<code>yld-site-legal-redline</code>. <span class="key"><del>struck red</del> removed</span><span class="key"><ins>underlined
green</ins> added</span>A link's address is shown after its words, ‹like this›. Draft for counsel. This page is for the
preview only and leaves the branch before any merge.
<br>The new page as a visitor sees it: <a href="/{name}">/{name}</a>. The other redline: <a href="/redline/{other}">{other}</a>.</div>
{chr(10).join(rows)}
</div></body></html>
"""


if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1])
    base = sys.argv[2] if len(sys.argv) > 2 else 'main'
    sha = subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--short', base], capture_output=True, text=True).stdout.strip()
    out.mkdir(parents=True, exist_ok=True)
    for name, title in (('privacy', 'Privacy Policy'), ('terms', 'Terms of Service')):
        old = subprocess.run(['git', '-C', str(ROOT), 'show', f'{base}:{name}.html'], capture_output=True, text=True,
                             check=True).stdout
        new = (ROOT / f'{name}.html').read_text()
        (out / f'{name}.html').write_text(page(name, title, f'main at {sha}', blocks(old), blocks(new)))
        ob, nb = blocks(old), blocks(new)
        print(f'{name}: {len(ob)} blocks today, {len(nb)} on the branch -> {out / (name + ".html")}')
