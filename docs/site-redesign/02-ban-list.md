# YLD-SITE ban list (SITE-5)

Written 2026-12-03. Every board and every build is checked against this list before it is shown, and the result is written down beside it. A rule that is broken on purpose is named with its reason, never left silent. The reasons are in `01-research-notes.md`.

One principle sits over the list: a single tell proves nothing, and the bundle does. So the check is not "zero items". It is "no item from part A, and any item from part B named and answered by something real".

## Part A. Never (Ben's bans, and the ones that follow from them)

**Look**
1. Inter, Roboto, Geist, Space Grotesk, Instrument Serif or a system font as the headline face.
2. Purple-to-blue or indigo gradients. Gradient text of any colour.
3. A centred hero over three equal feature cards.
4. A bento grid for its own sake. Equal cells are the tell; a layout that is composed is not.
5. Abstract 3D: blobs, orbs, rocks, ribbons, floating glass shapes. An object is on the page only if it is a card, a wallet, a receipt or a phone.
6. Glass cards with nothing in them. Glass as the default surface of every panel.
7. Emoji as icons. An icon set left untouched.
8. A glow or radial halo behind the hero. Coloured shadows as light.
9. A chip or pill above the headline. A pulsing dot. A kicker label above every heading. Numbered section labels.

**Words**
10. Stock headline moulds: "X, reimagined", "Meet X", "The all-in-one X", "Build faster", "Take control of your X", "Say goodbye to X", and the "Not X. Y." cadence.
11. Dash connectors between clauses (the app's own rule). Exclamation marks.
12. "Seamless", "effortless", "smart", "powerful", "unlock", "empower", "supercharge", "revolutionary", "AI-powered".
13. Fear lines. Reassurance about things the app never does.
14. Any vendor's name. "Bank" for a card company: the words are "credit card issuer".
15. The app's money words wall: "earned", "owed", "owe you", "untouched", "unspent", "this card year", "your statements".
16. "Automatic", "for you", "we handle it", or any word that says Yield acts where the cardholder acts. Yield shows and tells; the cardholder asks the store, switches the plan, makes the payment.
17. "Free" anywhere. Yield is paid, with no free trial.

**Honesty**
18. Reviews, star ratings, user counts, testimonials, press logos, "people saved" figures, countdowns, stock-left or seats-left widgets, live purchase toasts.
19. A figure that could be read as the visitor's own. Since SITE-33 (Ben, 2026-12-04) this is said once, in the line under the hero ("A sample card with sample figures. Yours depend on your cards.") and in the footer's disclaimer, not on every panel. A total that reads as a promise. A price nobody has ruled.
20. A real issuer's card art. A store or issuer logo. A card face that looks issued by Yield.
21. A product shot that is not a real app frame or a drawing labelled as one. Any frame showing an email address, a name or an account number.
22. A claim the app on `main` does not keep and that is not committed for launch. Each feature claim is traced to the app's own words before it is drawn.

**Motion and 3D**
23. The same fade-up on everything that scrolls into view. Bounce easing. Marquees. Parallax for its own sake.
24. Taking over the scroll. Any motion the visitor cannot scroll past at their own speed.
25. 3D that carries no meaning. A 3D library downloaded for an object that flat plates can draw.
26. A page whose first paint waits on 3D. Every 3D object has a still that loads first and is complete without motion.
27. Motion that ignores Reduce Motion. Under it, objects lie flat and states change at once.
28. A hero that fails on a mid-range phone: the build is tested at 390 wide on a throttled profile before it is tested on a desk.

## Part B. Allowed only when named and answered

These are on the 2026 lists and are also things Ben asked for or the app already is. Each use is written down with what answers it.

29. **A serif italic against a grotesk.** Allowed with a face that is not a default, and with a stated job. The job: the italic sets the result (what the cardholder gets) and nothing else. It is never a decorative accent word.
30. **A cream page.** It is the app's own day ground. Allowed when the accent is cold and the object is real.
31. **A dark page.** It is the app's own night ground. Allowed with no glow, body text at full contrast, and light that has a source and a shadow.
32. **Three examples together.** Allowed as one composed pile of unequal fragments, never as three equal cards in a row.
33. **Mono type.** Allowed where it is the material (a receipt, a figure in a ledger). Never as a decorative label style.
34. **A pastel page** (added for round 2). Pastel itself is on none of the lists; what travels with it is. Allowed when all of these hold: one flat field of one colour, with no gradient, halo or blurred shape; ink at full strength, never grey on a tint, with running text at 4.5 to 1 or better; one saturated accent that is not indigo or violet; objects with hard edges and a tight contact shadow, never a hairline border with a wide soft shadow, never one corner radius for everything; and a colour the product already owns, taken from the app and not from a trend chart.

## Added for round 3

35. **A sum that mixes money that came back with money that might.** Each kind keeps its own words and its own line: "back" for what posted, "left to use" for what is open, "to ask back" for a possible refund, "less over 12 months" for a published price. A seal marks only a completed match, never a possibility.
36. **A demonstration that cannot be read, stopped or replayed.** It plays once, holds on its answer, can be stepped through and replayed, and shows a pause while it moves. Its HTML is the finished answer, so Reduce Motion, a slow phone and no script all see the end state.
    *Amended for SITE-44 (Ben's word, 2026-12-04):* every demonstration now loops by itself while it is on screen, with no Replay and no numbered steps. A row of thin segments shows the steps; the current one fills as its step plays. The last step holds long enough to read (2 s plus 140 ms a word, 6 to 14 s), then the loop returns smoothly to the start. A tap on a segment goes to that step and holds 7 s. The loop stops off screen and in a hidden tab, and holds while keyboard focus is on its segments. There is no stop button: Reduce Motion stops every loop, and the HTML is still the finished answer for no script.
37. **The character named, or speaking.** It is decorative: screen readers skip it, it never carries the only sign of anything, and it never reacts to a price for Yield itself.

## The check, run on each board and build

1. Words: a script scans the page text for dash connectors, the money words wall, vendor names, "bank", "free", "automatic" and exclamation marks.
2. Claims: each sentence about the product is matched to the app's words on `main` or struck.
3. Figures: every dollar figure has "Example" in view.
4. Look: parts A and B read against the rendered page at 390 wide first, then at desktop.
5. Motion (builds only): Reduce Motion on, then a throttled phone profile, then no script at all. The page must still say everything.

## Round 1 boards, checked 2026-12-03

| | A. Daybook | B. Afterglow | C. Evergreen |
|---|---|---|---|
| Words script | clean | clean after one fix (an exclamation mark used as an icon, replaced) | clean |
| Part A | none found | none found after the second pass (a chip above the headline, a halo behind the wallet and a purple card face were drawn first and removed) | none found |
| Part B carried | 29 and 30 | 29 and 31 | 29 and 33 |
| Answered by | a real app part as the object (the card face and its "Back this year" line), a cold accent, the app's own corners and tilts | the wallet stands on a floor with a shadow, solid surfaces, the italic sets whole lines | the mono is a receipt, the one accent is the app's coral, no cream page and no dark glow |
| Open risk | nearest to the look many sites share | most colours on screen; Fold's use on the site is not ruled | green is not in the app; the receipt is the site's picture and not an app screen |

A first pass of all three boards drew a kicker label above the section heading and three fragments in an even row. Both were removed before the boards were filed.

## Round 2 boards, checked 2026-12-04

Both boards are pastel by Ben's word (SITE-8, round 2). Each sheet carries its own paragraph on what keeps it from reading as one more soft pastel site.

| | D. Printed | E. Page a day |
|---|---|---|
| Words script | clean | clean |
| Real card, store or carrier names | none | none |
| Part A | none found | none found |
| Part B carried | 29, 33 and 34 | 29, 32 and 34 |
| Answered by | the serif is the whole headline voice and the italic sets the result; the mono is a receipt; a flat field in the app's own pale blue, ink at full strength, the app's coral as the one accent on two things, a slot and a saw-cut paper edge | the serif is the whole headline voice; the three examples are torn pages in a pile and the month is a grid because it is a month; a flat field in the app's coral turned down, ink at full strength, ink blue only where a stamp or a pen would mark |
| Phone, first screen | headline, button, the whole card and the first lines of the receipt are above 664 px | headline and the whole pad are above 664 px; the button is above 844 px, and the bar's button is in view throughout |
| Open risk | the receipt is the site's picture and not an app screen | no card on the page; the blue accent is new to the app; a lighter register |

## Round 3 board, checked 2026-12-04

One board, F, by Ben's word: a demonstration in the hero, a chooser, three chapters, the quiet day, and two options for his ruling.

| | F |
|---|---|
| Words script | clean, except the one card name in the card search (option 2), which is there for Ben's ruling |
| Real names in any product picture | none |
| Part A | none found |
| Part B carried | 29 (one italic serif line per heading), 32 (the chooser's five rows are a list of the visitor's words, not cards of features), 33 (mono only on the receipt), 34 (pastel) |
| Added for round 3 | 35: the hero keeps "back", "left" and "ready to use" apart, and the seal marks only the counted bag fee. 36: the hero plays once and holds on frame 4, which is also its HTML. 37: the character's screen-reader label is replaced by "decorative" on the site |
| The one dark chapter | a stage for the champagne card and the gold "y", with no glow behind it and its text at full contrast; the rest of the page is pastel |
| Phone, first screen | the headline, the card, the character and the demonstration's panel sit above 664 px in every frame; the main button sits just below 664 px in every frame, and the bar's button is in view throughout |

## The build, checked 2026-12-04

| | Result |
|---|---|
| Words script on the built page | clean (three hits for a card name were the letters inside "purchases") |
| Real names in any picture | none; the card search's list stays empty and hidden until Ben gives it |
| Every dollar figure | sits in a section labelled "Sample" |
| No script | every demonstration shows its answer |
| Reduce Motion | every demonstration shows its answer; steps change at once |
| Keyboard | every control in order, each with a name; Enter works on the steps |
| Layout shift, lab | 0 on a throttled phone profile, through the hero's play, a full scroll and nine taps |

## Round 4 build, checked 2026-12-04 (SITE-33 to SITE-36, and the card search)

| | Result |
|---|---|
| Words script | clean; "sample" appears only in the line under the hero |
| Motion | transform and opacity only; layout shift 0 through the hero, a full scroll and the taps |
| Load, timed at compressed sizes | largest paint 0.58 s against the last round's 0.57 s |
| Keyboard, names, no script, Reduce Motion | as before: every control reachable and named, every answer shown at once |
| The character | 24 places, decorative, never named; the build refuses a page that names it |
| The card search | the app's own list and words; names in plain text, no art, no logos |
