# UI/UX pass (2026-12-11)

Objective: improve the visual and interaction quality of the whole site without changing its
identity. Scope: `styles/v3.css`, `styles/main.css`, `scripts/theme.js`, the shared `<head>` of the
16 pages, and the calculator's numeric inputs.

## What was inspected first

Both stylesheets in full for the parts touched, plus `theme.js`, the masthead/nav markup, the
calculator form and the print/reduced-motion blocks. Already present and left alone: fluid
`clamp()` type, `text-wrap: balance` on titles, `scroll-margin-top` on sections, smooth scroll,
`:focus-visible`, `prefers-reduced-motion`, print styles, `::selection`, hover states.

## Changes

| # | Change | Where | Why |
|---|--------|-------|-----|
| 1 | `color-scheme: light` / `dark` per theme | `main.css` `:root` and `[data-theme="dark"]` | Native scrollbars, form controls and canvas match the active theme |
| 2 | Inline pre-paint theme script | `<head>` of all 16 pages | Removes the flash of the wrong theme (page used to paint light, then switch to dark) |
| 3 | `theme-color` meta follows the toggle | `scripts/theme.js` | Mobile browser chrome matches the chosen theme |
| 4 | `text-wrap: pretty` on paragraphs | both stylesheets | Avoids orphan words; ignored by browsers that do not support it |
| 5 | `prefers-contrast: more` rules | both stylesheets | Stronger muted/faint text and lines when the user asks for more contrast |
| 6 | `forced-colors: active` rules | both stylesheets | Visible borders and a system highlight outline in Windows high-contrast |
| 7 | Bigger nav tap targets at <=700px | `v3.css` | `padding: 0.5rem 0` gives ~32px-high links (WCAG 2.5.8 minimum is 24px) |
| 8 | `inputmode="numeric" step="1"` | `calculator.html` (3 inputs) | Numeric keypad on mobile, whole-number stepping |
| 9 | `preconnect` corrected | the 6 pages that load Google Fonts | `crossorigin` is only needed for `fonts.gstatic.com`, not `fonts.googleapis.com` |

## Verification

- `npm run ci:validate`: html-validate 0 errors; linkinator 29 internal links, all 200.
- `node --check scripts/theme.js`: OK.
- CSS braces balanced: v3.css 234/234, main.css 359/359.
- Inline theme script present in all 16 HTML files (grep).
- Diff: 19 files, 56 insertions, 10 deletions.

## Socratic review of the claims

- **"No flash of the wrong theme"**: the script is inline in `<head>` and runs before the first
  paint, and it is present on all 16 pages. It was *not* observed in a browser (see limits).
- **"Tap targets >= 24px"**: computed from CSS (font 0.6rem, line-height 1.65, padding 0.5rem 0)
  -> ~32px. Not measured in a rendered mobile viewport.
- **"color-scheme improves native controls"**: the property is now set per theme; the actual
  scrollbar/control rendering was not inspected.
- **preconnect fix**: standard browser guidance; no measurement of connection reuse was made.

## Limits / residual risk

- **The in-app browser could not be used**: every tab reported `page_crashed` and never became
  ready, on `about:blank` and on the local server (ports 8000 and 8010). No screenshot or rendered
  check was possible in this environment.
- `text-wrap: pretty` is progressive enhancement; Firefox ignores it.
- The `forced-colors` and `prefers-contrast` rules are standard but were not exercised.
- Colors and contrast were not re-measured; the tokens were not changed, only the preference
  overrides were added.
