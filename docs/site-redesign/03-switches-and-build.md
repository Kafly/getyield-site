# YLD-SITE: how the page is built, and its two switches

## Building the page

`index.html` is generated. Edit `docs/site-redesign/tools/index.src.html`, then run, from the repo root:

    python3 docs/site-redesign/tools/build_index.py

The build adds the card's thickness, the step controls, and the character's drawings. The drawings in
`fold-moods.json` were produced by running the app's own drawing code unchanged. Each one is written once and
reused. Every use is decorative, and the build refuses a page that names the character.

`assets/site.css` and `assets/site.js` are hand-written. The demonstrations rely on three attributes:

- `data-step="k"` shows an element from step k on.
- `data-upto="k"` shows it until step k.
- `data-at` is the current step.

The HTML is always the finished answer. The script rewinds a demonstration only when motion is allowed. Reduce
Motion, a slow phone and no script therefore all show the answer at once.

## Switch 1: Notify me

Off, the page reads "Coming to iPhone." beside "Yield is a paid app." When the mailing service is set up:

1. In `index.src.html`, change `<html lang="en" data-notify="off">` to `data-notify="on"`.
2. Put the service's form address in the form's `action=""`.
3. Rebuild.
4. On the same change, apply the Privacy page's form sentences (SITE-25) and name the service in its section 05.

The form posts one field, `email`. It reads a JSON answer with `success`. If the service refuses a script request,
it falls back to an ordinary form post.

## Switch 2: will it work with my cards?

The section stays hidden while `assets/cards.json` holds no cards. To show it, fill the file:

    {"read": "Dec 4, 2026", "cards": [{"name": "Card name as Ben gives it"}, ...]}

`read` is shown under the results as "List read Dec 4, 2026." A name not in the list reads "Not here yet.
Coverage grows issuer by issuer." Names are plain text only. No logos, no card art.
