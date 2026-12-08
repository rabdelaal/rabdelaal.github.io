# GOAL: drastically better quality across the site and repo

Objective (user): "fais tout pour que ce soit drastiquement de meilleure qualité en tout point."
Scope: this repository (`rabdelaal.github.io`) only: the static site, its docs, and repo hygiene.
Baseline 2026-12-08: `npm run ci:validate` passes (html-validate OK; linkinator 29 internal links OK).

Tracking issue: https://github.com/rabdelaal/rabdelaal.github.io/issues/1

## Milestones

| # | Milestone | Done when | Status |
|---|---|---|---|
| M1 | Baseline audit (a11y, metadata, hygiene, content) | 4 audit reports in `docs/goal/` reviewed | done |
| M2 | Accessibility & semantics fixes | headings, contrast, modal focus, nav names, skip links | done (2 items consciously not fixed, see log) |
| M3 | Metadata & SEO consistency | description/canonical/OG/twitter on every page; 404 noindex | done |
| M4 | Repo hygiene & organization | archive folder, renames, README, CI gap, lockfile | done |
| M5 | Content & docs accuracy | no dead anchors; docs claims re-checked | done |
| M6 | Final validation + commit | `ci:validate` green; commit local | done (commit local; no push) |

Approval gate: no push, no publication. GitHub tracking issue and comments only.

## Verification ledger

- html-validate: 0 errors on all 16 pages (after every batch).
- linkinator: 29 internal links, all 200 (was 27; calculator and artifacts README now linked).
- In-page anchors: checked programmatically, 0 dead (after repointing stale `/#papers`-style links).
- `scripts/site.js`: syntax OK (`node --check`).
- WCAG contrast, computed: `--faint` 5.15/5.24 (light) and 7.46/8.07 (dark), `--v-warn` 5.51 (was 2.83-4.01).

## Socratic log

- **Metadata M4 (stale anchors):** the report's attribution was initially doubted (`index.html` looked
  guilty) because `Select-String` prints only the file name. Re-checked: it is `blog/index.html`.
  The report was exact; no correction.
- **Metadata m5 (sitemap lastmod vs file mtime):** rejected. `lastmod` describes when the URL content
  last changed on the site, which is the 2026-12-08 publication, not the original file mtime.
- **Metadata m7 (docs/ crawlable but not in sitemap):** decision: `docs/` is intentionally public
  (it was committed and pushed by the author). No change; no `Disallow`.
- **Metadata m8 (400x400 og:image):** accepted as a limit; no truthful 1200x630 image exists and
  generating one is out of scope here. The current image is kept and declared for what it is.
- **Accessibility (no static h1 in the served paper HTML):** not fixed. Paper content is rendered
  client-side; with JavaScript off nothing renders anyway. Heading *order* was fixed where it was
  broken (ssr-architecture, gepard: remaining h3 demoted to h2; cognitive-resonance: first h2 is now
  promoted too).
- **Accessibility (404 landmarks):** accepted. A standalone error page with one `main` is fine.
- **Hygiene M2 ("do not publish" manuscripts are public):** not deleted. Deleting the author's
  material is irreversible and needs his decision; they were moved to `papers/archive/` with an
  explicit status README instead.
- **Leftover "Validated" badges:** found independently of the audits: 8 reader pages still displayed
  green "System Validated / Research Validated / Validated Publication". All replaced with
  "Preliminary manuscript" (the site's honesty pass had missed them).
- **Content M16 (`audit.archived.json`):** confirmed. The V12 ZIP contains `audit.json`, `audit.log`
  and `audit.py`, not `audit.archived.json` (that file existed only in our test extraction).
  `docs/omega-v12-artifact.md` corrected.
- **Content C1–C3 / M4:** re-checked against the manuscripts before editing: the is-vTRN table is
  indeed 22.14 s / 60.2 % vs 2.83 s / 58.6 %, the vTRN speedups are 5.7x / 17.4x / 4.9x. The
  overclaiming sentences were rewritten in the is-vTRN, SyS-Fused and vTRN manuscripts, and the
  SPEAR status line now says preliminary. The remaining Major findings (M1–M15: concatenated paper,
  simulation-based "proven" claims, archived physics essays) are documented but not rewritten:
  that is an editorial decision on the author's material.
- **Content m1 ("13" vs 15):** false mismatch. 13 = 4 preprints + 9 archive manuscripts; 15 adds the
  2 engineering reports. No change.
- **Content m3 (CDN):** confirmed: the readers fall back to jsdelivr if the vendored marked fails.
  The "no CDN scripts" claim was therefore softened in the footer and README rather than removing
  the fallback.
