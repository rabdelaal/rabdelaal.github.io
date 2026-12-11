# Quality pass 2 (2026-12-11)

Request: "améliore en tout point persosite". Scope: this repository only.

## Baseline (verified before changes)

`npm run ci:validate`: html-validate 0 errors; linkinator 29 internal links, all 200.

Most findings of the first GOAL pass (`PLAN.md`, 2026-12-08) were already fixed and were
re-verified, not assumed: modal focus trap + focus restore (`scripts/site.js:164-170,249-258`),
`h1` on calculator and blog index, twitter cards on the homepage, contrast tokens
(`--faint` #6f6452/#8fa3b8, `--v-warn` #8a5700 light), paper reader skip links and
`aria-label`s, `spear.html` `lang="en"`, `404.html` `noindex` + `theme-color`.

## Changes made

| # | Change | Why |
|---|--------|-----|
| 1 | `<noscript>` fallback on all 9 paper readers, linking the paper's Markdown source | With JS disabled the reader showed "Loading paper content..." forever; now the source is reachable |
| 2 | `og:image:width/height/alt` and `twitter:image` + `twitter:image:alt` on `index.html` | The image is 400x400 (verified with System.Drawing); declaring it is truthful and improves social cards |

## Verified

- All 9 linked `.md` files exist (`Test-Path`: 9/9 True).
- `npm run ci:validate` after changes: html-validate 0 errors, linkinator 29 links all 200.
- Diff: 52 insertions, no deletions.

## Consciously not changed

- **1200x630 social image**: no such asset exists; generating one is a design decision.
- **Sitemap `lastmod`**: left at 2026-12-08. It is advisory; bumping it before deployment would
  be premature and mixing dates adds noise for little value.
- **`docs/` crawlable**: author decision (it is committed and pushed on purpose).
- **Static `h1` in paper readers**: the `h1` is injected from the Markdown; a static one would
  duplicate it. Server-rendering the papers is out of scope for a no-build static site.
- **`og:image` on the other 15 pages**: cards already show title + description; the marginal gain
  did not justify touching 15 heads.

## Residual risk

- `noscript` content was not tested in a browser with JavaScript actually disabled.
- Contrast and social cards remain static checks; live rendering was not tested.
