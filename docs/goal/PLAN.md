# GOAL: UI/UX style pass

Objective (user): "ameliore UI/UX style ; tout". Improve the visual and interaction quality of the
whole site without changing its identity (preprint / research-console editorial design).

Scope: `styles/v3.css` (homepage), `styles/main.css` (readers, blog, calculator, 404),
`scripts/theme.js`, and the shared `<head>` of the 16 HTML pages. No content rewrite.

Baseline 2026-12-11: `npm run ci:validate` green (html-validate 0 errors; linkinator 29 links 200).

Swarm decision: **not swarmed**. Every milestone touches the same two stylesheets and the same
page heads, so parallel scopes would overlap and conflict. AGENTS.md rule 4: work directly.

## Milestones

| # | Milestone | Done when | Status |
|---|---|---|---|
| M1 | Theme robustness (quick win) | `color-scheme` per theme; no flash of wrong theme; `<meta name="theme-color">` follows the toggle | done |
| M2 | Typography & reading polish (quick win) | `text-wrap: pretty` on prose; printed link URLs; measure checked | done |
| M3 | User-preference support | `prefers-contrast: more` and `forced-colors: active` rules exist | done |
| M4 | Mobile & control UX | nav tap targets >= 24px at small widths; numeric inputs get `inputmode`/`step` | done |
| M5 | Font loading | `preconnect` corrected (crossorigin only where needed) | done |
| M6 | Verification | `ci:validate` green; screenshots blocked (browser unavailable) | done with limits |
| M7 | Documentation & commit | ledger updated; local commit, no push | done |

## Ledger

- Baseline and final `npm run ci:validate`: html-validate 0 errors, linkinator 29 links 200.
- M6: the in-app browser crashed on every attempt (`page_crashed`); no visual check possible.
- Details, Socratic review and residual risk: `docs/goal/ui-ux.md`.
- Diff: 19 files, 56 insertions, 10 deletions. Commit local only, no push.
