# YLD-SITE research notes (SITE-5): what reads as machine-made in 2026, and what good designers do instead

Written 2026-12-03 on branch `yld-site-redesign-proposal`. This folder is kept out of the deployed site by `.vercelignore`.

## How this was gathered, and its limits

- A research pass on 2026-12-03 read the sources listed at the foot and returned a digest. Each finding below is marked **REPORTED** (a named source says it), **OBSERVED** (seen directly, by that pass in a page's source, or by me in the five reference images) or **INFERRED** (my reading, not a source's).
- I have not re-opened every source page myself. Version numbers and percentages are as the sources give them and should be re-read before any is quoted on the site. None is meant for the site.
- Could not be read: three Codrops case studies, wired.com, the Awwwards 2025 winner page, one Creative Bloq piece, and the licence pages of the paid type foundries. Nothing from them is used.
- Not found at all: any controlled evidence on what a web page should hold when it sits in front of a paid app with no free trial. Section 6 says so.

## 1. The tells

**The first bundle (REPORTED, seven or more independent sources agree).** A purple or indigo to blue gradient, Inter and nothing else, a centred hero with a generic headline, three equal icon cards under it, one corner radius and one padding value everywhere, gradient text, soft shadows.

**It has been counted once (REPORTED, single source).** Adrian Krebs scored about 1,500 launch pages with fixed checks: 22 percent tripped four or more of these patterns, 32 percent two or three, 46 percent one or none.

**The second bundle: the "tasteful" escape is now a default too (REPORTED, several sources).** This is the finding that matters most for us, because it is where a careful brief lands by accident.
- A cream or beige page with a high-contrast serif and a terracotta accent.
- One serif italic accent word inside an otherwise sans headline. Instrument Serif with Inter or Geist is named as the model's own favourite pairing; Space Grotesk and Geist are named too.
- A small chip or pill above the headline, often with a pulsing dot. A kicker label above every heading. Numbered section labels.
- A near-black page with one acid or vermilion accent. A dark page with coloured glows, a radial halo behind the hero, grey body text that barely passes contrast.
- Glass on every panel. Cards inside cards. A thin 1 px border with a huge soft shadow.

**Icons and pictures (REPORTED).** Emoji as icons. An untouched icon set in thin lines. No real screenshot of the product anywhere.

**Words (REPORTED).** Dash connectors everywhere. "Seamless", "robust", "empower", "unlock". Headline moulds: "Build the future of X", "X, reimagined", "Your all-in-one platform", "Build faster. Ship smarter.", and the short "Not X. Y." cadence. A row of round-number statistics. "Trusted by leading brands". Placeholder testimonials.

**Motion (REPORTED).** The same fade-up on every element as it scrolls in, bounce easing, marquees, dots that pulse forever.

**The caveat (REPORTED, single source, and I agree).** No single tell proves anything. On a set of 202 design-led sites the median score was zero even though a third use purple and a quarter use Inter. In Han Kim's words, "the AI look is the bundle of defaults with nothing compensating."

## 2. What the five references carry (OBSERVED, my own look)

The references are worth following for four things: a calm base with one unexpected accent, a serif against a grotesk, one real object, and product fragments as tilted cards. They also carry tells, and two kinds of thing Ben's brief already bans.

| Reference | Worth keeping | Do not copy |
|---|---|---|
| 1, green with coral | the accent used once, on the button and one card; the fanned cards | a centred hero over three cards; a kicker line above the headline; one italic line as the accent; a glow behind the cards |
| 2, cream with baby blue | a cold accent on a warm page; a serif title with one italic word | star rating, review count, "only 6 left", "33 people have this", a live purchase toast |
| 3, maroon with cyan | two-colour italic headline; the accent as the light in the picture | a chip with a dot above the headline; "seats sold 274 of 300" |
| 4, blue with orange | the accent as one small sun | a rating with a count; "2 cabins left"; the coloured full stop |
| 5, pink with a 3D card | one object, lit like a product photograph, nothing else | abstract rock forms beside it (decoration with no meaning); and for us, a card that looks issued by the brand, because Yield issues no card |

**INFERRED.** The pairing Ben asked for (a serif italic against a grotesk) is itself on the lists. It can stay if the face is not one of the defaults, if the italic has a job that can be stated as a rule, and if the rest of the page does not complete the bundle.

## 3. What strong designers do instead

- **Motion is rationed (REPORTED, Kowalski, Freiberg, Vercel's guidelines).** Interface motion stays under about 300 ms, animates only position and opacity, can be interrupted, and shows where a thing came from. Motion is used for cause and effect or for a rare, deliberate moment.
- **Delight sits in rare moments, not everywhere (REPORTED, Family).**
- **The type is chosen and owned (OBSERVED in page source, 2026-12-03).** Cash App, Family, Copilot, Robinhood's card page and Teenage Engineering each ship a face that is theirs or licensed for them. Linear uses Inter on purpose, with a display cut and a built colour system, which is why Inter there does not read as a default (INFERRED).
- **One hero object, usually filmed, not live (OBSERVED).** Apple Card's hero and Robinhood's Gold Card hero are pre-rendered video with a still shown first. None of the consumer finance leaders checked showed a live 3D engine in its first response.
- **Live 3D is kept for sites where handling the object is the point (REPORTED, Igloo Inc, Daylight).** Those teams show a still first, load the 3D after the page is usable, cap the pixel ratio at 2, and test on weak phones.
- **Scroll stories are short (REPORTED, Nielsen Norman Group).** Taking over the scroll disorients people. Keep it brief, never change direction, avoid it on phones.
- **Custom cursors are not worth it on a phone-first page (INFERRED).**

## 4. 3D on a phone, done responsibly

- **Budgets for live 3D (REPORTED).** About 100 draw calls a frame and under 100,000 vertices on a phone; pixel ratio capped at 2; textures 2048 px or smaller in a compressed GPU format; no more than three lights; draw only when something changes; start nothing until the object scrolls into view.
- **The first paint (REPORTED, web.dev).** A canvas does not count as the largest paint. A still image does. So the still must be the element that loads first, and it must be good on its own.
- **Reduce Motion (REPORTED).** Swap to the still. No rotation on its own. State changes happen at once.
- **Flat objects do not need a 3D engine (REPORTED, weak evidence, and INFERRED).** A card, a wallet of two panels and a paper receipt are flat plates. CSS 3D transforms move them with no library to download.
- **Consequence for this site (INFERRED).** All three proposed objects are built from flat plates in CSS, with a still image first and a flat still under Reduce Motion. If a later direction wants a filmed material (brushed metal, real leather), the Apple Card pattern applies: a short pre-rendered clip with a still, never a live engine.
- **Scroll-driven animation in CSS** is reported as newly available across the main browsers as of October 2026. Re-check before relying on it; a small script is the fallback.

## 5. Type

- **Named as over-used (REPORTED).** Inter, Roboto, the system font, Geist, Space Grotesk, Instrument Serif, a Playfair-style italic on cream.
- **Free, open licence (OFL), with a true italic:** Newsreader, Source Serif 4, Fraunces, Cormorant Garamond.
- **Free for commercial use under Fontshare's licence (not open source):** Gambetta, Zodiak, Sentient, Boska; Switzer, General Sans, Cabinet Grotesk, Satoshi.
- **Free grotesks that are not Inter:** Host Grotesk, Funnel Display, Hanken Grotesk, Schibsted Grotesk, Familjen Grotesk.
- **Paid, if wanted later (licences not checked here):** Martina Plantijn, GT Sectra, Canela; Söhne, ABC Diatype, Matter.
- **The app's own faces** are the iPhone system faces (rounded for titles and money). A system font as the headline face is banned on the site, so the site cannot simply reuse them. The round-1 boards use Host Grotesk with Newsreader italic, Boska italic with Switzer, and Gambetta with Funnel Display.

## 6. Paid apps with no free trial

- **REPORTED (RevenueCat, State of Subscription Apps 2026).** Median download-to-paid by day 35 is 10.7 percent for apps with a hard paywall and 2.1 percent for freemium. One-year retention is close to equal (27 against 28 percent on yearly plans). Refund rate is given as 2.5 against 2.9 percent.
- **REPORTED.** No source splits hard paywalls by trial and no trial, and none breaks out finance.
- **Not found.** Controlled evidence on what a page in front of such an app should contain.
- **INFERRED.** People who reach a hard paywall and pay have decided before they arrive. The page should therefore say plainly that Yield is paid, with no free trial, before the store does, and spend the rest of its length showing what the payment buys, in the product's own surfaces.

## 7. Pastel pages (added for round 2, 2026-12-04)

A second, shorter pass, with the same marks and the same limits.

- **Pastel is not itself a named tell (REPORTED, three lists agree by omission).** Krebs, Impeccable and Han Kim's checker name no pastel, lilac, clay or soft-illustration rule. What they name is what usually comes with it: gradients and halos behind the hero, grey text on a coloured ground, a hairline border with a wide soft shadow, one corner radius on everything, cards inside cards, an icon tile above each heading, and purple as the untouched default.
- **Contrast (REPORTED, W3C).** Running text needs 4.5 to 1 against its ground and large text 3 to 1; thin faces read fainter than the number says.
- **How pastel and flat colour are owned (OBSERVED in page styles, 2026-12-03, by that pass).** Klarna: one near-black ink, white, one pink, its own typeface, almost no gradients. Teenage Engineering: no gradients, no blur, square corners, one red. Cash App: greys and one green, its own typeface. Family: off-white, near-black ink, one blue, its own typeface. Two counter-examples carry many gradients. The pattern (INFERRED): a tinted near-black ink, one saturated accent, a typeface that is theirs, and flat fields.
- **Ownership by naming (REPORTED, single source).** Afterpay commissioned and named one colour. Wise moved from flat brand illustration to distinctive 3D objects.
- **Trends (REPORTED).** Pantone's colour for 2027 is a teal blue, and a forecaster's colour for 2026 is a teal, so teal and aqua accents will be everywhere (INFERRED). Nothing found names powder blue, peach or butter as over-used or as fresh.
- **Trust and conversion.** Nothing found that isolates a pastel palette from everything else. Not claimed.
- **Consequence for round 2 (INFERRED).** A pastel board is safe when the pastel is unmistakably a colour and not a cream, lies in one flat field, carries near-black ink, has one saturated accent that is not indigo or violet, and holds an object from the product with hard edges. Lilac is the riskiest pastel because it sits beside the purple default.

Sources for this section: Krebs and Impeccable as above (https://impeccable.style/slop); Han Kim, https://github.com/hankimis/ai-design-tells; W3C, https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html; Creative Boom, https://creativeboom.com/insight/10-trends-creatives-are-so-over-in-2026/ and https://www.creativeboom.com/work/clearpay-pantone/; Tearsheet, https://tearsheet.co/marketing/from-safe-blue-to-citrus-green-how-wise-rebranded-to-an-identity-that-is-exciting-and-good-for-its-bottom-line/; Wallpaper, https://wallpaper.com/design-interiors/pantone-colour-of-the-year-2027.

## Sources

Tells: Adrian Krebs, https://adriankrebs.ch/blog/design-slop/ (2026-04-20). Han Kim, https://pypi.org/project/ai-design-tells/ (2026-06-02). Utsubo, https://www.utsubo.com/blog/built-with-ai-trust-signals-2026 (2026-06-23). Kosta Canatselis, https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c (2026-07-23). Impeccable, https://impeccable.style/. Anthropic cookbook, https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics (2025-10-21). Ken Imoto, https://dev.to/kenimo49/anthropic-rewrote-frontend-design-skill-3-ai-design-cliches-named-with-hex-codes-22m4 (2026-07, second-hand). 925studios, https://www.925studios.co/blog/ai-slop-design-tells (2026-06-14). Naz Hamid, https://nazhamid.com/journal/craft-is-not-culture (2026-05-24).

Craft: Emil Kowalski, https://emilkowal.ski/ui/you-dont-need-animations and https://emilkowal.ski/ui/great-animations. Rauno Freiberg, https://rauno.me/craft/interaction-design. Vercel, https://vercel.com/design/guidelines. Family, https://benji.org/family-values. Linear, https://linear.app/now/how-we-redesigned-the-linear-ui. Igloo Inc case study, https://www.awwwards.com/igloo-inc-case-study.html. Daylight, https://basement.studio/blog/creating-daylight-the-devex. Nielsen Norman Group, https://www.nngroup.com/articles/scrolljacking-101/.

3D and the platform: Utsubo, https://www.utsubo.com/blog/threejs-best-practices-100-tips. model-viewer, https://modelviewer.dev/examples/loading/. web.dev, https://web.dev/articles/lcp, https://web.dev/articles/prefers-reduced-motion, https://web.dev/blog/web-platform-10-2026. https://caniuse.com/webgpu.

Paywalls: RevenueCat, https://www.revenuecat.com/state-of-subscription-apps-2026/ and https://www.revenuecat.com/blog/growth/hard-paywall-vs-freemium. Adapty, https://adapty.io/blog/mobile-app-monetization-2026/. Phiture, https://phiture.com/mobilegrowthstack/web-to-app-flows-mobile-growth/.
