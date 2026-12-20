# Accessibility audit

Scope: 16 HTML pages (`index.html`, `calculator.html`, `404.html`, `blog/*.html` ×4, `papers/*.html` ×9), plus the CSS and JS they depend on. Static site, read-only audit. Date: 2026-12-08.

Method: every HTML file was read in full; CSS colour pairs were checked with the WCAG relative-luminance formula; paper content is JS-rendered, so its heading structure was checked against the Markdown sources it fetches. No browser/keyboard testing was performed.

**No Critical findings.** Every page has `lang`, a `<title>` and at least one landmark; no image lacks alt, no external `target="_blank"` link lacks `rel="noopener"`, and no `<a href="">`/`href="#"` placeholders exist.

## Findings (ranked)

| Severity | Page | Line | Issue | Evidence | Suggested fix |
|---|---|---|---|---|---|
| Major | calculator.html | 44 | No `<h1>`; the page title is an `<h2>` | `<h2 class="section-title">AI Architecture Cost <em>Calculator</em></h2>`; only other heading is `<h3>Estimated Monthly Cost</h3>` (82) | Make the page title `<h1>`, the results title `<h2>` |
| Major | blog/index.html | 48 | No `<h1>`; document starts at `<h2>` | `<h2 class="section-title">Notes from the <em>lab</em></h2>`; entries are `<h3>` (58, 67, 76) | Use `<h1>` for the page title, `<h2>` for entries |
| Major | papers/*.html (all 9) | 67 | No `<h1>` in the served HTML; all headings and content are injected by JS | `<div id="content">Loading paper content...</div>`; h1 is only created after fetch (e.g. papers/vtrn.html:107-112) | Add a static `<h1>` (paper title) or server-render the content |
| Major | papers/cognitive-resonance.html | 86 | Never gets an `<h1>`: source has one `##` heading and the promote script only looks for `h3` | `Cognitive Resonance Cascade.md:64` = `## Algorithm 1...`; cognitive-resonance.html:101 = `querySelector('#content h3')` | Promote the first `h2` too, or add a static h1 |
| Major | papers/ssr-architecture.html | 107 | Heading-level skip: 26 `h3` in source; first is promoted to `h1`, the other 25 stay `h3` with no `h2` | `The SSR Architecture_ The Three-Kernel System.md:1` (`### ...`), promote logic ssr-architecture.html:107-112 | Demote the remaining headings (h3→h2), or don't promote |
| Major | papers/gepard.html | 107 | Same heading-level skip: 10 `h3`, first promoted to `h1` | `GEPARD_ ... .md` headings are all `###`; gepard.html:107-112 | Same as above |
| Major | index.html | 558-560 | Modal is not a real modal for keyboard users: no focus trap, and closing does not return focus (focus stays on a now hidden button) | `closeModal()` only toggles `visible`/`aria-hidden` (scripts/site.js:164-167); focus is set on open (161) but never restored; Escape handler at 245-246 | Trap Tab inside `#modal-content`, restore focus to the opener on close |
| Major | styles/*.css (all pages) | main.css:14, 49 · v3.css:17, 40 | "Faint" text fails WCAG AA contrast (needs 4.5:1 for normal text): 2.83:1 light / 3.20:1 dark (main), 2.88:1 / 3.62:1 (v3) | `--faint:#9a8f7a` on `--paper:#f6f1e7`; `#516577` on `#0a0e14`; `#9a8f7a` on `#f7f3ea`; `#566b80` on `#06090e`. Used for small text, e.g. main.css:395 (`.row-year`), 627-630 (`.footer-colophon`), 690 (`.metadata-label`); v3.css:1027-1035 (`.v-footer-nav`, `.v-colophon`) | Darken `--faint` in the light theme and lighten it in the dark theme to reach ≥4.5:1 |
| Minor | index.html | 78 | Skip link bypasses the hero to `#systems` instead of the main landmark | `<a class="skip-link" href="#systems">Skip to content</a>`; `<main id="top">` (104) | Point it at `#top` (or `main`) |
| Minor | calculator.html | 81 | Calculated values are not announced; results container is a plain div | `<div id="results" class="calculator-results">`, values written at 148-151 | Add `aria-live="polite"` (or `role="status"`) to `#results` |
| Minor | calculator.html | 30-33, 112-115 | Internal links point to anchors that don't exist on the homepage (`/#services`, `/#papers`) | index.html only has `#systems #applied #research #trajectory #labs #notes #contact` | Link to `/#applied` and `/#research` (or add the anchors) |
| Minor | 404.html | 13-23 | No header/nav/footer landmarks and no skip link | `<body class="v3">` → only `<main>` | Acceptable for a standalone error page; otherwise add the masthead/footer |
| Minor | blog/index.html | 31-36 | Five nav links target non-existent homepage anchors (`#about`, `#skills`, `#projects`, `#papers`, `#timeline`) | index.html ids are `systems/applied/research/trajectory/labs/notes/contact` | Update to the real ids |
| Minor | blog/*.html (3 posts) | 31-33 / 31-34 | `/#papers` nav and footer links are dead | Same missing id as above | Use `/#research` |
| Minor | blog/astralagi-lessons.html | 31, 78 | `/#projects` links are dead | Same | Use `/#labs` (or the matching exhibit id) |
| Minor | papers/cognitive-resonance.html | 24 | `Papers` link points to `/index.html#papers` (missing id) | index.html has no `id="papers"` | Use `/#research` |
| Minor | papers/*.html (all 9) | 23 | `<nav>` landmark has no accessible name | `<nav style="display: flex; ...">` (no `aria-label`) | Add `aria-label="Paper tools"` |
| Minor | papers/*.html (all 9) | 17 | Visible label "Back" but accessible name "Go to homepage" (WCAG 2.5.3 label-in-name) | `<a href="/" aria-label="Go to homepage"> ... Back </a>` | Use `aria-label="Back to homepage"` or drop the aria-label |
| Minor | papers/*.html (all 9) | 11-15 | No skip link before the header | `<body>` starts with decorative divs then `<header>` | Add a skip link to `main.paper-main` |
| Minor | papers/spear.html | 2 | Mixed-language document: `lang="fr"` but title, "Back", print button and metadata labels are English; the body Markdown is French | `<html lang="fr">`; English chrome at 7, 21, 28, 53-66; French body in `SPEAR_ ... .md` | Keep `lang="fr"` on the content container and `lang="en"` on the chrome (or vice versa) |
| Minor | index.html / 404.html | v3.css:24, 555, 869 | Light-theme warning colour is 4.01:1 on the page background, below AA for the tiny badge text | `--v-warn:#a86a00` on `--v-bg:#f7f3ea`; used by `.v-pill--proto` and `.v-lab-badge--proto` (0.55rem) | Darken `--v-warn` in the light theme |

## What looks fine

- `lang` is present on every page (only spear.html is mixed-language); every page has a unique title.
- index.html has exactly one h1 and a clean h1 → h2 → h3 order; all four blog post pages have one h1 and proper h2 sections.
- Landmarks are present on index, calculator and blog pages (`header`/`nav`/`main`/`footer`); navs are labelled except on paper pages.
- The only `<img>` (index.html:133) has meaningful alt text; all icon-only buttons (print, theme, timeline prev/next, modal close) have accessible names; the decorative `.tl-dot` is `aria-hidden`.
- Calculator form: every control has a matching `<label for>`, and the submit button is `type="submit"`.
- External links: all 14 `target="_blank"` links carry `rel="noopener"` (some also `me`); no empty `href`.
- Focus outlines exist in both stylesheets (`:focus-visible`), and `prefers-reduced-motion` is handled.

## Summary of counts per page

| Page | Critical | Major | Minor |
|---|---|---|---|
| index.html | 0 | 2 (modal focus, faint contrast) | 2 (skip target, v3 warn contrast) |
| calculator.html | 0 | 2 (no h1, faint contrast) | 2 (results not announced, dead anchors) |
| 404.html | 0 | 1 (faint contrast) | 2 (landmarks, v3 warn contrast) |
| blog/index.html | 0 | 2 (no h1, faint contrast) | 1 (dead nav anchors) |
| blog/the-transformer-is-not-the-endgame.html | 0 | 1 (faint contrast) | 1 (dead `/#papers`) |
| blog/latency-hiding.html | 0 | 1 (faint contrast) | 1 (dead `/#papers`) |
| blog/astralagi-lessons.html | 0 | 1 (faint contrast) | 2 (dead `/#papers`, `/#projects`) |
| papers/ssr-architecture.html | 0 | 3 (no static h1, heading skip, faint contrast) | 3 (nav name, back label, no skip link) |
| papers/ssr-omega.html | 0 | 2 (no static h1, faint contrast) | 3 (nav name, back label, no skip link) |
| papers/vtrn.html | 0 | 2 | 3 |
| papers/is-vtrn.html | 0 | 2 | 3 |
| papers/sdrc.html | 0 | 2 | 3 |
| papers/sys-fused.html | 0 | 2 | 3 |
| papers/gepard.html | 0 | 3 (no static h1, heading skip, faint contrast) | 3 |
| papers/cognitive-resonance.html | 0 | 3 (no static h1, no h1 ever, faint contrast) | 4 (nav name, back label, no skip link, dead `/#papers`) |
| papers/spear.html | 0 | 2 (no static h1, faint contrast) | 4 (nav name, back label, no skip link, mixed lang) |

## Limits / residual risk

- Contrast was computed from the declared hex tokens, not measured on the rendered page; gradients, opacity and the dark scanline overlay could shift the real values. The `--faint` failures are large enough (≈1.7 points below AA in the worst case) to be safe to flag.
- Paper pages load Markdown at runtime; heading order was inferred from the Markdown sources. If those files change, the heading findings (ssr-architecture, gepard, cognitive-resonance) change with them.
- Keyboard behaviour of the timeline drag, the modal trap and the playground widgets was reasoned from the code, not tested in a browser.
