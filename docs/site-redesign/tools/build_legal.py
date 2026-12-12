#!/usr/bin/env python3
# YLD-SITE SITE-47: builds privacy.html and terms.html from docs/site-redesign/legal/legal_text.py.
# Keeps each page's header and footer as they are; writes the title block, the contents and the document.
# Refuses a page that breaks Ben's rules for these texts (the checks are listed in REFUSE below).
import html, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'docs/site-redesign/legal'))
import legal_text as T  # noqa: E402

LINK = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
BOLD = re.compile(r'\*\*(.+?)\*\*')


def inline(s: str) -> str:
    out, last = [], 0
    for m in LINK.finditer(s):
        out.append(html.escape(s[last:m.start()], quote=False))
        out.append(f'<a class="inline" href="{html.escape(m.group(2))}">{html.escape(m.group(1), quote=False)}</a>')
        last = m.end()
    out.append(html.escape(s[last:], quote=False))
    return BOLD.sub(r'<b>\1</b>', ''.join(out))


def body(sections, summary: str) -> tuple[str, str]:
    toc = ['  <aside class="toc">', '    <h5>Contents</h5>']
    doc = ['  <main class="doc">', '    <div class="summary">', '      <span class="lab gold">The short version</span>',
           f'      <p>{inline(summary)}</p>', '    </div>']
    for i, (short, heading, blocks) in enumerate(sections, 1):
        toc.append(f'    <a href="#s{i}">{i} · {html.escape(short, quote=False)}</a>')
        doc += ['', f'    <section id="s{i}">', f'      <h2><span class="n">{i:02d}</span>{html.escape(heading, quote=False)}</h2>']
        for kind, val in blocks:
            if kind == 'p':
                doc.append(f'      <p>{inline(val)}</p>')
            elif kind == 'h3':
                doc += ['', f'      <h3>{html.escape(val, quote=False)}</h3>']
            elif kind == 'ul':
                doc += ['      <ul>'] + [f'        <li>{inline(x)}</li>' for x in val] + ['      </ul>']
            else:
                sys.exit(f'unknown block {kind}')
        doc.append('    </section>')
    toc.append('  </aside>')
    doc.append('  </main>')
    return '\n'.join(toc), '\n'.join(doc)


def build(path: str, title: str, sections, summary: str) -> str:
    p = ROOT / path
    src = p.read_text()
    head = src[:src.index('<div class="legal-head">')]
    foot = src[src.index('<footer class="lfoot">'):]
    toc, doc = body(sections, summary)
    page = (head + '<div class="legal-head">\n  <div class="halo"></div>\n  <div class="wrap">\n'
            '    <a href="/" class="back">← Back to home</a>\n'
            f'    <h1>{title}</h1>\n    <div class="meta">\n'
            f'      <span class="lab">Last updated · {T.UPDATED}</span>\n'
            f'      <span class="lab">{len(sections)} sections</span>\n    </div>\n  </div>\n</div>\n\n'
            '<div class="wrap legal-body">\n' + toc + '\n\n' + doc + '\n</div>\n\n' + foot)
    return page


# What the two pages must never carry (Ben's word of 2026-12-12 and the lane's rules).
VENDORS = ['Supabase', 'Postmark', 'Anthropic', 'Expo', 'SerpAPI', 'Keepa', 'Bright Data', 'Census', 'broadbandmap',
           'PostHog', 'Vercel', 'Loops', 'PostgreSQL', 'OpenAI', 'Google']
REFUSE = [
    (r'href="[^"]*\.html', 'a link with .html (one link form: clean paths)'),
    (r'href="https?://(www\.)?getyield\.io', 'an absolute link to this site (one link form: root paths)'),
    (r'—', 'an em dash'),
    (r'\bbanks?\b', 'the word bank (SITE-2: say card issuer)'),
    (r'18 credit cards|six issuers', 'the card count (item 4: a pointer to the list in the app)'),
    (r'Position is stated|never graded', '"Position is stated, never graded" (item 4)'),
    (r'which card to apply for', 'the old apply line (item 4: the 10-07 wording)'),
    (r'parser|cached|caching|census block|coordinates|signatures, quoted|tracking pixels', 'mechanism detail (item 3)'),
    (r'[Ss]ubscription|auto-?renew|free trial|\$\d', 'subscription or price words (item 4: not until the paywall ships)'),
    (r'authoris|licence|behaviour|counsell|organisation|honour|recognis|anonymis|fictionalis', 'British spelling'),
]


def check(name: str, page: str) -> None:
    text = re.sub(r'<svg.*?</svg>', '', page, flags=re.S)
    for v in VENDORS:
        if re.search(rf'\b{re.escape(v)}\b', text):
            sys.exit(f'{name}: names {v} (item 3: Plaid and Apple only; every other provider is a category)')
    for pat, why in REFUSE:
        m = re.search(pat, text)
        if m:
            sys.exit(f'{name}: {why}: {m.group(0)!r}')
    if f'Last updated · {T.UPDATED}' not in page:
        sys.exit(f'{name}: the date is not the one date')


if __name__ == '__main__':
    pages = {'privacy.html': build('privacy.html', 'Privacy Policy', T.PRIVACY, T.PRIVACY_SUMMARY),
             'terms.html': build('terms.html', 'Terms of Service', T.TERMS, T.TERMS_SUMMARY)}
    for name, page in pages.items():
        check(name, page)
    # every link into the other page names a section that exists
    for name, page in pages.items():
        for target, sec in re.findall(r'href="/(privacy|terms)#s(\d+)"', page):
            n = len(T.PRIVACY if target == 'privacy' else T.TERMS)
            if not 1 <= int(sec) <= n:
                sys.exit(f'{name}: /{target}#s{sec} points past the last section ({n})')
    for name, page in pages.items():
        (ROOT / name).write_text(page)
        print(f'wrote {name}: {len(page)} bytes')
