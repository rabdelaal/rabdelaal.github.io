# UI/UX redesign pass (2026-12-11)

Objective: "refais complètement le design, level website of the year, motion design, impressive,
de goût". Full redesign of the homepage / 404 layer.

## Direction: SIGNAL

Editorial-instrument aesthetic: warm paper or deep space, variable serif display (Fraunces),
mono telemetry (IBM Plex Mono), kinetic ticker, oversized ghost numerals, scroll-driven motion.
The identity (preprint / research console) is kept; the execution is rebuilt.

Scope: `styles/v3.css` (rewritten, ~1120 lines, filename kept for link stability),
`index.html` (markup hooks), version bump `v3.css?v=4`. The paper readers, blog and calculator
(`main.css`) are untouched.

## What changed

| Area | Before | After |
|---|---|---|
| Palette | flat tokens | warmer paper / deeper space, hairline grid at 64px, accent glow radial |
| Hero title | static, `br` | two masked lines that rise and unrotate on load (`v4-line`) |
| Lede | plain paragraph | editorial drop cap |
| Hero | none | blinking eyebrow, scroll cue, parallax portrait frame that shifts on hover |
| Evidence strip | static | numbers in tabular display face, hover highlight |
| New: ticker | none | infinite marquee of research themes, pauses on hover, duplicated for seamless loop |
| Sections | flat | giant outlined numeral per section (`data-num`), drifting with scroll |
| Motion | simple fade | load choreography + CSS scroll-driven reveals (`animation-timeline: view()`), progress bar (`scroll(root)`) |
| Cards / rows | basic hover | lift, accent border, icon nudge, sliding archive rows |
| Footer | text | oversized outlined "ABDEL-AAL" wordmark |
| Nav | underline toggle | animated underline that grows from the left |
| Motion safety | reduced-motion | reduced-motion kept, scroll timelines gated behind `@supports` + `no-preference`, touch hover neutralised |

## Verification

- `npm run ci:validate`: html-validate 0 errors; linkinator 29 internal links, all 200.
- CSS braces balanced: 305/305.
- New hooks present in HTML (15 occurrences): `v-progress`, `v-ticker`, `v-line`, `data-num`, `v-scroll-cue`.
- Progressive enhancement: scroll timelines only where supported; `data-reveal` (JS IntersectionObserver) kept as fallback.

## Socratic review

- **"Motion design"**: the load choreography and scroll reveals are CSS-only and degrade to static
  where unsupported. Not observed in a browser (see limits).
- **"No regressions"**: HTML validates and every internal link resolves; the timeline JS and its
  DOM ids were not changed.
- **"Kept a11y"**: contrast tokens unchanged in intent (re-verified values match the earlier audit
  targets); ticker is `aria-hidden`; progress bar is decorative.

## Limits / residual risk

- **Not verified visually**: the in-app browser crashes in this environment; no screenshot was
  possible. Rendering, contrast in the new palette and the ticker animation were not seen live.
- Scroll-driven animations depend on `animation-timeline` support; older browsers fall back to the
  JS reveal.
- `main.css` pages keep the previous look; only the homepage/404 were redesigned.
