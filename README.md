# Romain Abdel-Aal — Research & Architecture

Personal site of Romain Abdel-Aal: COO of Levier IA, independent researcher and solution architect.
Designed as a **specimen poster** — kinetic lab-sheet maximalism (Unbounded · Fraunces · IBM Plex Mono).
Two palettes: ink-slab dark by default, warm paper (vermilion pins) via the theme toggle.
No frameworks: vanilla HTML/CSS/JS, scripts served locally.

## What's on the site

- `index.html` — one-page site: hero + evidence strip, §01 Systems (6 flagship projects),
  §02 Applied AI (capabilities), §03 Research (4 preprints, 2 engineering reports and 9 archived
  manuscripts), §04 Trajectory (interactive
  timeline with search/drag/keyboard), §05 Labs (incubating work), §06 Lab Notes, §07 Contact.
  The homepage styles live in `styles/v4.css` + `styles/v4-layout.css` (scoped to `body.v4`); `styles/main.css` still
  drives the paper readers, blog pages and the calculator, and `styles/v3.css` still dresses `sponsors.html`, `calculator.html` and `404.html`.
- `blog/` — Lab Notes: short technical essays (`index.html` + 3 notes).
- `papers/` — research papers: preprints and engineering reports as PDF, plus Markdown manuscripts
  (`*.md`) with lightweight HTML readers.
- `papers/archive/` — unlinked preliminary manuscripts kept for the record (not peer-reviewed; see
  `papers/archive/README.md` and `docs/full-md-quarantine.md`).
- `papers/artifacts/` — downloadable OMEGA V11/V12 research artifacts (code, checkpoints, logs and
  SHA-256 manifests).
- `docs/` — working documentation: artifact notes, research repositories, account synergies and the
  `full.md` quarantine review. Publicly readable once deployed.
- `404.html` — static not-found page (served automatically by GitHub Pages).
- `sponsors.html` — verified CPU-only benchmarks for XENO-2765 / XPv4 / Vocabulary Horizon, 1-command repro instructions, corporate GitHub Sponsors tiers, and 5-day CPU/RAG audit booking.
- `calculator.html` — AI architecture cost calculator (client-side only), linked from the footer.
- `images/` — portrait.
- `scripts/` · `styles/` — site JavaScript and the two stylesheets (`main.css` for readers/blog/
  calculator, `v3.css` for the homepage).
- Root files: `sitemap.xml`, `robots.txt`, `LLM.txt`, `humans.txt`, `AGENTS.md`, `package.json`,
  `.htmlvalidate.json`, `.github/workflows/ci.yml`.

## Local preview

```bash
python -m http.server 8000
```

Open http://localhost:8000 — no build step required. Paper pages fetch their Markdown and render
it client-side with the vendored `scripts/marked.min.js`.

## Validation (CI)

GitHub Actions validates HTML and internal links on every push/PR to `main`:

```bash
npm ci
npm run ci:validate
```

Notes

- `node_modules` is **not** committed (see `.gitignore`). `scripts/marked.min.js` is vendored on
  purpose so paper rendering works without any network dependency.
- Dark theme by default; `data-theme="light"` (top-right toggle) switches to the warm paper palette.

## Contact

Romain Abdel-Aal — romainabdelaal@gmail.com
GitHub: [rabdelaal](https://github.com/rabdelaal) (professional) · [bahira](https://github.com/bahira) (active)
