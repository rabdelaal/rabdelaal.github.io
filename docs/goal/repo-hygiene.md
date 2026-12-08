# Repository hygiene audit

**Repository:** `rabdelaal.github.io` (static GitHub Pages site)
**Branch:** `main` · **Audit date:** 2026-12-08 · **Mode:** read-only (only this report was written)
**Scope:** full working tree, excluding `.git/` and `node_modules/`; plus `.gitignore`, `README.md`, `package.json`, `.github/workflows/ci.yml`, `.htmlvalidate.json`.
**Baseline:** `npm run ci:validate` is reported green in `docs/goal/PLAN.md` (html-validate OK; linkinator 27 internal links OK).

## Method

- Enumerated every file with `Get-ChildItem -Recurse`, then checked each asset/asset class for references with `Select-String` across `*.html`, `*.md`, `*.js`, `*.xml`, `*.txt`.
- Resolved every root-relative `href`/`src` in all HTML files, and every `fetch('...')` target in `papers/*.html`, against the file system.
- Compared sitemap entries, index links, reader pages, and the dispositions recorded in `docs/full-md-quarantine.md`.
- Inspected git index state (`git ls-files`, `git check-ignore`), file sizes, and the ZIP entry listings.
- Scanned text files for common secret patterns (`sk-…`, `ghp_…`, `AKIA…`, `api_key=…`, `BEGIN … PRIVATE KEY`, `password=…`).

**Verified:** no missing internal references (all root-relative `href`/`src` and all 9 `fetch()` targets exist); no exact duplicate files; all 16 HTML files are covered by the CI html-validate globs; no secret pattern matched in tracked text files.

**Not verified / residual risk:** the contents of PDFs, the image, and the files inside the two ZIPs were not content-scanned (ZIP entry names only); external URLs were not fetched; git history was not scanned for past secrets; binary checkpoints inside the artifacts cannot be audited as text. The site was not executed in a browser.

## Inventory (working tree)

| Kind | Count | Notes |
|---|---|---|
| HTML pages | 16 | 1 root (`index.html`), 1 `404.html`, 1 `calculator.html`, 4 `blog/`, 9 `papers/` readers |
| Markdown | 26 | 18 in `papers/`, 1 `papers/artifacts/README.md`, 6 in `docs/`, 1 `docs/goal/PLAN.md`, plus `README.md` |
| PDF | 6 | all linked from `index.html` and `sitemap.xml` |
| ZIP artifacts | 2 | 3,130,777 B (V11) and 2,025,357 B (V12) |
| Scripts / styles | 5 / 2 | all referenced |
| Image | 1 | `images/profileromain.jpg`, referenced |
| Tracked size | ~6.5 MB | dominated by the two ZIPs (~5.1 MB together) |

## Findings

### Critical

| # | Path | Issue | Evidence | Action |
|---|---|---|---|---|
| — | — | **None found.** No dead internal reference, no referenced-but-missing asset, no secret pattern in tracked text files, and CI validates every HTML file that exists. | See "Verified" above. | — |

### Major

| # | Path | Issue | Evidence | Action |
|---|---|---|---|---|
| M1 | `papers/*.md` (9 files): `_PROJECT OMEGA-SENTINEL SESSION REFLECTIONS].md`, `FROM NOISE TO SINGULARITY_ …md`, `MATHEMATICAL_PROOFS.md`, `Parametric Amplification from Vacuum_ …md`, `PROOFS.md`, `Recursive Holographic Resonance_ …md`, `The Chrono-Lock Protocol_ …md`, `The Permeability of Hard Limits_ … (1).md`, `The Sentinel Protocol_ …md` | **Orphan manuscripts: publicly served but unreachable from the site.** | None of the 9 is referenced by any `href`, `fetch()`, script or `sitemap.xml` entry. Only the 9 reader-paired `.md` files are fetched. `README.md` says "9 archived manuscripts", but `papers/` contains 18 `.md`; the 9 reader sources are the ones actually linked. | **Decide explicitly:** (a) link them from `index.html` §03 and add them to `sitemap.xml`, or (b) move them to `papers/archive/` (safe: nothing references them), or (c) remove them from the public repo if they are not meant to be published. Do not leave them silently served. |
| M2 | `papers/_PROJECT OMEGA-SENTINEL SESSION REFLECTIONS].md`, `papers/FROM NOISE TO SINGULARITY_ …md`, `papers/MATHEMATICAL_PROOFS.md` | **Documents explicitly marked "do not publish" are in the public tree.** | `docs/full-md-quarantine.md` §2 marks #3, #4 and #12 "do not publish" (session summary, unsupported tunnelling theorem, a "proof" that a probability exceeds unity). These files are under the GitHub Pages root, so they are public even if unlinked. | **Move out of the deployed tree or delete** (they are unreferenced, so no link breaks). Never delete without this note: they are *not* referenced, but the decision is editorial. |
| M3 | `papers/Parametric Amplification …md`, `papers/PROOFS.md`, `papers/The Chrono-Lock Protocol …md`, `papers/The Permeability … (1).md`, `papers/The Sentinel Protocol …md` | **Documents marked "rebuild before publication" are public.** | `docs/full-md-quarantine.md` #5/#11, #10, #8, #9, #6 respectively. All are unreferenced (see M1). | Quarantine or rebuild before leaving them public. |
| M4 | `papers/sys-fused.html`, `papers/sdrc.html`, `papers/is-vtrn.html`, `papers/vtrn.html` (and their fetched `.md`) | **Linked reader pages whose source documents are marked "rebuild before publication".** | Quarantine #14 (SyS-Fused), #16 (SDRC), #17 (is-vTRN), #20 (vTRN). These pages *are* referenced from `index.html` (lines 459–483), so they must not simply be deleted. | Review/rebuild the content; if withdrawn, update `index.html`, `sitemap.xml` and the reader page together. |

### Minor

| # | Path | Issue | Evidence | Action |
|---|---|---|---|---|
| m1 | `papers/_PROJECT OMEGA-SENTINEL SESSION REFLECTIONS].md` | Malformed file name: leading `_`, no opening `[`, dangling `]`, spaces. | File name literally starts with `_PROJECT` and ends with `].md`. | Rename if kept (e.g. `project-omega-sentinel-session-reflections.md`); otherwise remove per M2. |
| m2 | `papers/The Permeability of Hard Limits_ … (1).md` | Duplicate-download suffix `(1)` although no unsuffixed copy exists in the repo. | Only one Permeability file is present; no exact duplicate anywhere (MD5 scan). | Rename to drop ` (1)` (unreferenced, safe). |
| m3 | `papers/MATHEMATICAL_PROOFS.md` vs `papers/PROOFS.md` | Confusing near-identical names for two different documents. | Distinct content: Sentinel UFT proofs vs Floquet/CIM proofs (also quarantine #12 and #10). | Rename to descriptive names, e.g. `sentinel-uf-theory-proofs.md` and `floquet-dynamics-proofs.md`. |
| m4 | `papers/*` naming | Mixed conventions in one flat folder: `kebab-case.html` alongside `Title Case With Spaces_ …md`, `ALLCAPS.md`, `_…].md`. | See inventory. | Standardize on lowercase kebab-case for new files; rename unreferenced ones first. Do **not** rename the 9 reader sources without updating the matching `fetch()` string. |
| m5 | `calculator.html` | Orphan page: no page links to it (only `sitemap.xml` and `README.md` mention it). | No `href` to it in any HTML/JS. | Add a nav/footer link from `index.html` (and blog), or accept sitemap-only discovery. |
| m6 | `papers/artifacts/README.md` | Unreferenced documentation. | Not linked from `index.html` (which links only the two ZIPs) nor from `sitemap.xml`. | Link it next to the artifact rows, or leave as in-folder documentation (low impact). |
| m7 | `README.md` | Layout documentation is incomplete/inaccurate. | §"What's on the site" (lines 8–23) omits `docs/`, `scripts/`, the `styles/` split beyond a mention, `sitemap.xml`, `robots.txt`, `LLM.txt`, `humans.txt`, `package.json`, `.github/`. It says "9 archived manuscripts" while 18 `.md` exist in `papers/`. | Document the full layout and the 9-vs-18 manuscript distinction; mention `npm run serve` (already in `package.json`). |
| m8 | `package-lock.json` | Lockfile present on disk (109,006 B) but **ignored and untracked**; CI installs with `npm install`. | `git ls-files package-lock.json` is empty; `git check-ignore -v` → `.gitignore:3`. (The audit brief assumed it was tracked; it is not.) | Either accept non-reproducible installs, or remove it from `.gitignore`, commit the lockfile and switch CI to `npm ci`. |
| m9 | `.github/workflows/ci.yml` (lines 24–28), `package.json` (line 10) | CI does not check JS-loaded Markdown (`fetch()` targets) nor pages not reachable from `index.html`. | `linkinator ./index.html --recurse` follows anchors only; it never executes `fetch('…md')`, and `calculator.html` / `404.html` are not linked from `index.html`. Currently all `fetch()` targets exist, so this is a latent gap, not a live break. | Add an existence check for the 9 `fetch()` targets, or make linkinator crawl the whole built site instead of only `index.html`. |
| m10 | `papers/artifacts/omega-v11-artifact.zip` (3,130,777 B), `omega-v12-artifact.zip` (2,025,357 B) | Large binaries for a Pages repo. | ~5.1 MB of the ~6.5 MB tracked total; ZIPs contain checkpoints (`*.pt`, ~217 KB each), logs, WASM/C sources and checksum manifests. | **Keep** (intentional downloadable research artifacts, linked from `index.html` and `sitemap.xml`). Note only: Git history will retain both versions forever if replaced. |
| m11 | `docs/` | Internal review notes are publicly served. | `docs/README.md` itself warns that pushing makes everything readable at `/docs/`. Includes `full-md-quarantine.md`, which quotes problematic claims. | Intentional per the docs, but decide whether `docs/` should be excluded from the Pages deployment. |

## Per-file disposition of the suspicious manuscripts

Reference check: no HTML page, Markdown file, script or sitemap entry references any of these; every one is **orphan**. Quarantine disposition is quoted from `docs/full-md-quarantine.md`.

| File under `papers/` | Reference status | Quarantine disposition |
|---|---|---|
| `_PROJECT OMEGA-SENTINEL SESSION REFLECTIONS].md` | orphan | #3 — do not publish |
| `FROM NOISE TO SINGULARITY_ …md` | orphan | #4 — do not publish |
| `MATHEMATICAL_PROOFS.md` | orphan | #12 — do not publish |
| `Parametric Amplification from Vacuum_ …md` | orphan | #5/#11 — rebuild |
| `PROOFS.md` | orphan | #10 — rebuild |
| `The Chrono-Lock Protocol_ …md` | orphan | #8 — rebuild |
| `The Permeability of Hard Limits_ … (1).md` | orphan | #9 — rebuild |
| `The Sentinel Protocol_ …md` | orphan | #6 — rebuild |
| `Recursive Holographic Resonance_ …md` | orphan | #7 — keep as preliminary page (yet unlinked) |

## README, .gitignore, CI, git

- **README:** run instructions are correct (`python -m http.server 8000` / `npm run serve`; `npm install` then `npm run ci:validate`). Layout documentation is incomplete (m7). It correctly states `node_modules` is not committed and `marked.min.js` is vendored.
- **.gitignore:** covers `node_modules/`, `package-lock.json`, OS/IDE files and `*.log`. There is no generated build output to ignore. `node_modules/` and `package-lock.json` are indeed present on disk but untracked (verified with `git check-ignore`).
- **CI:** `ci.yml` runs exactly the two `package.json` commands (`ci:validate` is split into two steps). It validates all 16 HTML files. Gaps: JS-loaded Markdown and non-index-reachable pages (m9).
- **Git / binaries:** the two artifact ZIPs are the only large binaries (m10); PDFs are ≤ 363,309 B. Branch `main`, clean except the untracked `docs/goal/`.
- **Secrets:** no obvious token/API-key/private-key/password pattern in tracked text files. Residual risk: ZIP/PDF/image contents and git history were not scanned.

## Proposed clean layout

Nothing referenced is moved here; every path in the left column that stays is linked from `index.html`/`sitemap.xml` or fetched by a reader.

```
persosite/
├─ index.html 404.html calculator.html        # link calculator from index (m5)
├─ blog/                                      # index.html + 3 notes (all linked)
├─ papers/
│  ├─ <reader>.html  (9)                       # KEEP flat: index links them, each fetches its .md relatively
│  ├─ <reader source>.md (9)                   # KEEP beside readers: renaming requires updating fetch()
│  ├─ *.pdf (6)                               # KEEP flat: index + sitemap link them directly
│  ├─ proofs/                                 # renamed mathematical proof docs, e.g.
│  │  ├─ floquet-dynamics-proofs.md            # was PROOFS.md
│  │  └─ sentinel-uf-theory-proofs.md          # was MATHEMATICAL_PROOFS.md (or quarantine it)
│  ├─ archive/                                # the remaining preliminary manuscripts, if kept public
│  └─ artifacts/
│     ├─ omega-v11-artifact.zip
│     ├─ omega-v12-artifact.zip
│     └─ README.md                            # link it from index (m6)
├─ docs/                                      # decide: keep public or exclude from deployment (m11)
├─ images/profileromain.jpg
├─ scripts/ (5) · styles/ (2)
├─ .github/workflows/ci.yml
├─ package.json · .htmlvalidate.json · .gitignore
└─ README.md · AGENTS.md · LLM.txt · humans.txt · robots.txt · sitemap.xml
```

**Quarantine set (do not deploy):** the three "do not publish" manuscripts, and the five "rebuild" manuscripts until rebuilt. Because GitHub Pages serves the repository root, "not published" can only be achieved by removing them from the repo (or from the deployed branch/folder), not by unlinking them.

## Recommended order of work

1. Decide the fate of the 9 orphan manuscripts (M1) and apply the quarantine dispositions (M2/M3) in the same pass.
2. Rename `(1)` and `_…].md` only if those files are kept (m1–m3).
3. Link `calculator.html` and `papers/artifacts/README.md`, or accept their current state (m5–m6).
4. Update `README.md` layout section (m7).
5. Close the CI gap for `fetch()` targets (m9).
6. Decide on the lockfile policy (m8).
