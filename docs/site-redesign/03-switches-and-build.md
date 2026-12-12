# YLD-SITE: how the page is built, and its two switches

## Building the page

`index.html` is generated. Edit `docs/site-redesign/tools/index.src.html`, then run, from the repo root:

    python3 docs/site-redesign/tools/build_index.py

The build adds the card's thickness, the step segments, and the character's drawings. The drawings are the
character in `for-ben/looks/MASCOT/final` (SITE-35), copied under `tools/mascot/day` and `tools/mascot/night` with
`poses.json`. Each place gets its own inline copy with its own ids, so its ears and eyes can move on their own. Every
copy is decorative, and the build refuses a page that names the character. To take a new drawing, copy the folder
again and rebuild.

`assets/site.css` and `assets/site.js` are hand-written. The demonstrations rely on three attributes:

- `data-step="k"` shows an element from step k on.
- `data-upto="k"` shows it until step k.
- `data-at` is the current step.

The HTML is always the finished answer. The script rewinds a demonstration only when motion is allowed. Reduce
Motion, a slow phone and no script therefore all show the answer at once.

### The loops (SITE-44)

- Every demonstration loops by itself, but only while it is on screen and the tab is shown. It picks up where it
  stopped. Keyboard focus on its segments holds it.
- Its steps show as thin segments (`.ctrl.segs` in the chapters, `.hsteps` in the hero), in the section's own ink.
  The current segment fills as its step plays. The fill is the loop's clock: one composited animation per
  demonstration, which `site.js` pauses and resumes.
- Step times are each demonstration's `data-durs`. The last step holds 2 s plus 140 ms for each word that step brings,
  from 6 s to 14 s. Set `data-hold` on a demonstration to override it. Then the segments clear over 0.45 s, and the
  loop starts again from its first step. Every change uses the same transitions as SITE-34, so the return is smooth.
- A tap on a segment goes to that step and holds it for 7 s, or its own time if longer. A category in "Which card?"
  does the same for that answer.
- With Reduce Motion, nothing loops or fills. The last step shows, still, and the segments work by tap.
- What is on screen is read when the page scrolls or resizes, not by an IntersectionObserver. While any observer is
  watching, Chrome restyles the page on every frame of every animation, and a loop would pay for that all along. For the
  same reason, one-off animations fill `backwards`, not `both`, so none stays held once it ends.
- The build refuses a page that still has a Replay control or a numbered step.

## Switch 1: Notify me

Off, the page reads "Coming to iPhone." beside "Yield is a paid app." When the mailing service is set up:

1. In `index.src.html`, change `<html lang="en" data-notify="off">` to `data-notify="on"`.
2. Put the service's form address in the form's `action=""`.
3. Rebuild.
4. Nothing on the Privacy page changes with it (SITE-47): its section 02 already describes the launch email, and its
   section 05 names the service by its category, email delivery.

The form posts one field, `email`. It reads a JSON answer with `success`. If the service refuses a script request,
it falls back to an ordinary form post.

## Switch 2: will it work with my cards? (on, by Ben's word on SITE-24 (2))

The list is the app's own, built by:

    python3 docs/site-redesign/tools/cards_from_app.py [path-to-app-repo]

It reads the app repo read only, from `refs/remotes/origin/main` as it is on disk (no fetch, pull, checkout, stash or
worktree), and writes `assets/cards.json`. Then run `build_index.py` again, so the page's "List as of" date matches.

- **Cards:** `supabase/seed.sql`, the app's copy of the production card catalog, filtered as the app's Supported cards
  page filters it (`src/lib/supportedCatalog.ts`): active cards only, and a card closed to new applicants is hidden only
  when an open card carries its name.
- **Each card's line:** from `src/components/meridian/cardCatalogCopy.ts`, as the page uses it. A rewards-only card, or
  a card whose line does not begin with "Credits", shows "Rewards only"; a line that begins "Credits" shows "Credits
  tracked". Never more than the app's own line.
- **A card not on the list** gets the page's own words: "No card matches “…” yet. Coverage grows issuer by issuer,
  depth first."
- **The date** is the date of the app commit it read, shown as "List as of …".

**When the catalog changes:** the app regenerates `supabase/seed.sql` from production after any migration that changes
catalog data (its own rule). So when `seed.sql` or `cardCatalogCopy.ts` changes on the app's main, run the two scripts
above and publish the change, on Ben's token. The script prints how many cards it read and listed, as a check.

## The legal pages (SITE-47)

`privacy.html` and `terms.html` are generated: edit `docs/site-redesign/legal/legal_text.py`, then run
`python3 docs/site-redesign/tools/build_legal.py`. It keeps each page's header and footer and refuses a page that names a
provider other than Plaid and Apple, links with `.html` or to an absolute getyield.io address, carries a price or
subscription word, or gives the two pages different dates. The site went live with this text on its own (Ben's word,
2026-12-12). The app's copy (`src/screens/legal/legalContent.ts` in yield-app) changes later, once, in one pass with its
migration and the new words of the "Our Terms changed" sheet, taking its text from this same file word for word. The
subscription clause stays off the page until the paywall ships; its draft is kept outside this public repo.

`python3 docs/site-redesign/tools/redline_legal.py redline main` writes `redline/privacy.html` and `redline/terms.html`:
main's text against the working tree's, for the preview. The `redline/` folder leaves the branch before any merge.
