# Content accuracy audit

**Repository:** `rabdelaal.github.io` (static GitHub Pages site)
**Date:** 2026-12-08 · **Mode:** read-only (only this report was written)
**Scope:** `index.html`, the nine `papers/*.html` readers and the `.md` they render, every other
`papers/**/*.md`, `docs/*.md`, and cross-document numbers.

**Snapshot caveat:** the working tree was being edited concurrently during this audit
(`papers/archive/` was created, the readers' green "Validated" status labels were changed to
"Preliminary manuscript", canonical tags were added). Findings and line numbers below reflect the
tree as read at the end of the audit; re-check a line before editing.

## What was verified

- **Links:** every root-relative `href`/`src` in all 16 HTML files resolves to an existing file
  (index links to all 4 preprint PDFs, the 2 engineering PDFs, both artifact ZIPs, all 9 readers,
  the 4 blog pages, `/blog/`, styles, scripts and the portrait). `papers/artifacts/README.md` is
  linked from `index.html:447`.
- **Reader fetch targets:** all 9 `fetch('…md')` paths in the readers exist.
- **In-page anchors:** scanning every `href="#…"` against the `id=` set of the same page gives
  0 broken anchors across all HTML pages.
- **CI baseline:** `npm run ci:validate` passes (html-validate clean; linkinator 29 internal links).
- **Artifact ZIPs:** every SHA-256 in `omega-v11/SHA256SUMS` (44 entries) and in
  `SHA256SUMS.json` (32 entries) matches the file it names; `vocab_audit.json`, `vocab.csv`
  (24 data rows + header), the V12 `audit.json` metric table, and the V11/V12 manifest counts in
  `docs/omega-v11-artifact.md` / `docs/omega-v12-artifact.md` all match the archives.
- **Sitemap:** 23 URLs, no duplicates, each resolves; 404 excluded. Consistent with
  `docs/goal/metadata-audit.md:38`.

## What could not be verified

- External GitHub repository contents/counts (`docs/research-repos.md`, `docs/account-synergies.md`) —
  no network access to the repositories in this session.
- `docs/full-md-quarantine.md` line-number claims about `full.md` — the source is outside the repo
  (`C:\Users\Yuri\Downloads\full.md`) and is not present here.
- PDF contents beyond the first page of `proof-elasticity.pdf`, and the contents of the 6 PDFs in
  general.
- Whether named journals/foundations cited in the archived manuscripts exist (web searches for the
  two "Submitted to …" journal names returned no results, which is not proof they do not exist).

---

## Ranked findings

### Critical

| # | File:line | Issue | Evidence | Suggested fix |
|---|---|---|---|---|
| C1 | `papers/The Inertial-Speculative Temporal Residue Network (is-vTRN)_ …md:8`, `:21`, `:56` | Abstract and intro report "a **comparable level of learning accuracy**" and "a new state-of-the-art"; the paper's own table shows **lower** accuracy. | Table at `:50-51`: SOTA Transformer 22.14 s / **60.2%**; is-vTRN 2.83 s / **58.6%**. `:53` says "neither model mastered … the limited training epochs", `:56` says "Both models achieved a similar level of accuracy". The reader `papers/is-vtrn.html` renders this verbatim. | Say plainly that is-vTRN is 7.8× faster but 1.6 points less accurate on one task, one run; drop "state-of-the-art" and "fundamental architectural superiority" (`:8`). |
| C2 | `papers/Fused Synaptic Speculation (SyS-Fused)_ …md:8`, `:166` | Calls a toy experiment "a large-scale text classification task" and "a new state-of-the-art". | `:70`: "**Testbed:** A 20,000-sample synthetic dataset with a 33-word vocabulary … Logistic Regressor". No dataset, model or scale in the paper supports "large-scale" or SOTA. | Rename to a synthetic logistic-regression benchmark; remove SOTA wording (`:8`, `:166`). |
| C3 | `papers/SPEAR_ Symbolic Policy Evolution for Ante-hoc Robust Control.md:5` | Declares "**Publication de Recherche Validée**" while the site calls it a working note. | `index.html:502`: "Working note · symbolic policy evolution"; `index.html:507-511`: "none has a venue, DOI, independent replication or peer review … Nothing here should be cited as established work." | Replace with the same "Preliminary manuscript / not peer reviewed" status used elsewhere. |

### Major

| # | File:line | Issue | Evidence | Suggested fix |
|---|---|---|---|---|
| M1 | `papers/The SSR Architecture_ The Three-Kernel System.md:76-80` | The file is **two different documents concatenated**: the first ends with "8. References" at `:76`, then the second starts at `:80` ("The SSR Architecture: The Three-Kernel System") with no title page and runs to `:140`. | `:1` title "The Speculative State-Residue (SSR) Paradigm…"; `:80` a second title. The reader renders both as one page. | Split into two files (or truncate after `:76`) and point the reader at the intended one. |
| M2 | `papers/The SSR Architecture_ The Three-Kernel System.md:6`, `:74`, `:140` | "results are definitive", "proving its fundamental superiority", "a new state-of-the-art", "we have proven", "would utterly dominate" from a Python cost simulator. | `:44`: "a discrete-time simulation in Python"; no hardware measurement. | Hedge to simulation-based estimates. |
| M3 | `papers/The SSR Omega Architecture_ …md:8`, `:15`, `:20`, `:22-23` | Calls the foundations "three **validated** … innovations" and "empirically validated"; says "We have **proven**". | Same `:8` paragraph also says the design "is **hypothesized**". No experiment is reported. | Remove "validated/proven"; keep "hypothesized blueprint". |
| M4 | `papers/The Vectorized Temporal Residue Network (vTRN)_ …md:8`, `:82`, `:151` | "a gap that widens **exponentially** with scale" / "exponentially more efficient" / "empirically validated". | Table `:78-80`: speedups **5.7× → 17.4× → 4.9×** at 800/2,400/5,000 tokens (not monotone, one sequence each). | Report the three measured ratios and their non-monotonicity. |
| M5 | `papers/Speculative Decomposition with Residue Correction (SDRC)_ …md:67`, `:137` | "prove the superiority" although the same sentence says "both models struggled"; conclusion calls it "architecturally superior" and "validated". | `:67`; no baseline table or seeds in the text. | Restate as inconclusive on this task. |
| M6 | `papers/GEPARD_ Genetic Evolving Policy …md:148` | Model-output placeholder left in a published manuscript. | `:148`: "(The complete, all-in-one Python script from the previous turn would be included here.)" | Remove or include the actual code. |
| M7 | `papers/Cognitive Resonance Cascade.md:140-141` | Internal grader note left in a published manuscript. | `:139-141`: `// TRANSMISSION_END`, `// AISCORE: 80 -> 90`, `// REASON: …`. | Delete `:139-141`. |
| M8 | `papers/archive/MATHEMATICAL_PROOFS.md:16`, `:22`, `:28`, `:60` | A "proof" that a probability exceeds 1; "Infinite Battery", "Gravity Drive", "Infinite Energy". | `:16`: "the probability $P_{tunnel}$ **can exceed unity**"; `:60`: "the 'Unstable' zone is where **Infinite Energy** is harvested". | Retitle as speculative essay or withdraw (the archive README already marks it "do not publish"). |
| M9 | `papers/archive/PROJECT_OMEGA-SENTINEL_SESSION_REFLECTIONS.md:3`, `:13`, `:19` | Session summary asserts a physical/AGI breakthrough. | `:3`: "**STATUS:** SINGULARITY ATTAINED"; `:13`, `:19`: "We proved that …". | Withdraw or rewrite without "proved". |
| M10 | `papers/archive/FROM NOISE TO SINGULARITY_ …md:21`, `:178` | "100% syntactic fidelity", "100% mathematical certainty". | `:21`, `:178`. No measurement. | Qualify as design goals. |
| M11 | `papers/archive/The Chrono-Lock Protocol_ …md:1`, `:12`, `:330`, `:342` | Crypto OTP claim, "proven", journal submission, unverifiable internal citation. | `:12`: "**100.00% Bit Match Rate** … mathematically indistinguishable … One-Time Pad"; `:330`: "We have proven that Synchronization is a distinct state of matter"; `:1`: "Submitted to The IEEE Transactions on Information Forensics and Security"; `:342`: "Internal Report #77-Alpha". | Relabel as preliminary; remove submission line unless recorded. |
| M12 | `papers/archive/The Sentinel Protocol_ …md:1`, `:12`, `:198`, `:210-213` | Overclaims plus self-referential references. | `:12`: "100% matched One-Time Pads"; `:198`: "We have empirically proven…"; `:1`: "Submitted to The Journal of Artificial General Intelligence & Physical Computation"; `:213`: "Sentinel, T. (2025). Project Prometheus…". | Qualify claims; give verifiable citations or none. |
| M13 | `papers/archive/The Permeability of Hard Limits_ …md:1`, `:232`, `:244`, `:264`, `:292-294` | Unsupported quantitative claims and unverifiable references. | `:232`: "+300 Clicks over standard Epsilon-Greedy"; `:244`: "3.0x improvement"; `:264`: "prediction is absolute"; `:292-294` cite "Mir, O.", "Roy, D." with no venue/DOI. | Present as hypotheses; remove unverifiable citations. |
| M14 | `papers/archive/Recursive Holographic Resonance_ …md:1`, `:12`, `:159`, `:169` | Headline numbers from a small demo presented as validated; self-citation. | `:12`: "100% reconstruction fidelity … ~130,000 tokens/second … 8.0 KB"; `:159`: "We have proven that"; `:169`: "Institute for Advanced Algorithmic Physics". | State input size and seed; mark as preliminary. |
| M15 | `papers/archive/Parametric Amplification from Vacuum_ …md:4`, `:203` | Self-affiliated institute and self-citation presented as external work. | `:4`: "Institute for Advanced Algorithmic Physics"; `:203`: "Abdel-Aal, R. (2025) … Institute for Advanced Algorithmic Physics". | Mark as own unpublished work. |
| M16 | `docs/omega-v12-artifact.md:23` | Lists an artifact file that is **not in the archive**. | `:23`: "`joint_learned.json` (plus `audit.archived.json`, a preserved copy of the archived audit)". Neither the ZIP (33 entries) nor `SHA256SUMS.json` (32 entries) contains `audit.archived.json`. | Remove the mention or add the file and its digest. |
| M17 | `index.html:380` | Preprint version label does not match the PDF. | `index.html`: "Four preprints (PDF, **v0.1**…)"; `papers/proof-elasticity.pdf` p.1: "28 November 2026 | **Preprint v1.0** (not peer reviewed)". | Read the version from each PDF or drop the version number. |
| M18 | `index.html:496`; `papers/cognitive-resonance.html:63` | Document misdescribed in both places. | The paper (`Cognitive Resonance Cascade.md:4`) is "A Probabilistic, Population-Based **Metaheuristic for Complex Black-Box Optimization**"; index says "layered reasoning architecture"; the reader says "**Neural Resonance / AI Ethics**". | Use the paper's own title/subject. |
| M19 | `index.html:507-511` vs `papers/archive/*.md:1` (Chrono-Lock, Sentinel Protocol, Permeability, Recursive Holographic) | The homepage says "none has a venue, DOI … or peer review", while four public manuscripts carry "Submitted to \<journal\>" statements. | Submission lines listed in M11–M14. | Either remove the submission lines or soften the homepage sentence. |

### Minor

| # | File:line | Issue | Evidence | Suggested fix |
|---|---|---|---|---|
| m1 | `index.html:154` | Evidence-strip count differs from the §03 breakdown in `README.md`. | `index.html` "13 Listed manuscripts & preprints" (= 4 preprints + 9 archive); `README.md:11` lists "4 preprints, 2 engineering reports and 9 archived manuscripts" (15 items). | Make the label explicit ("13 research manuscripts") or align the counts. |
| m2 | `index.html:414-418` | "Code & artifacts for the preprints" implies all four are covered. | `docs/research-repos.md:12`: Learning to Prove has "No public artifact in the material available". | Say which preprints have artifacts. |
| m3 | `index.html:731` | "No frameworks, no CDN scripts". | All 9 readers fall back to `https://cdn.jsdelivr.net/npm/marked/marked.min.js` if the local copy fails (`papers/ssr-architecture.html:100`, `cognitive-resonance.html:94`, and 7 others). | Drop the CDN fallback or soften the claim. |
| m4 | `docs/README.md:5-11` | Documentation index is incomplete. | The table lists 5 files; `docs/goal/` now contains `PLAN.md`, `accessibility-audit.md`, `metadata-audit.md`, `repo-hygiene.md` (and this report). | Add a `docs/goal/` row. |
| m5 | `docs/goal/metadata-audit.md:17` | Stale: says 8 of 9 reader pages have "no canonical". | All 9 readers now have `rel="canonical"` (`papers/*.html:11`, `spear.html:12`) — added after the audit was written. | Re-check before acting on M1. |
| m6 | `docs/goal/PLAN.md:5` | Baseline number is stale. | "linkinator 27 internal links OK"; the current run scans **29** links (index now also links `calculator.html` and `papers/artifacts/README.md`). | Update the baseline. |
| m7 | `index.html:382` | "nine older working manuscripts" while 18 `.md` exist under `papers/` (9 reader sources + 9 in `papers/archive/`). | `papers/archive/README.md:3-5` explains the extra 9, but the homepage never mentions them. | Say "nine listed … (nine more are archived)" or link the archive note. |

---

## Summary

- **Links and anchors are clean:** every internal link target exists and no in-page anchor is broken. The CI baseline passes.
- **The validation-status problem is now gone from the HTML:** at the start of the audit, 8 of 9 readers showed a green "Validated" status ("Core Validated", "System Validated", "Research Validated", "Experiment Validated", "Validated Publication") while `index.html` called the same documents Preliminary/Exploratory. Those labels were changed during the audit to "Preliminary manuscript" (is-vTRN keeps "Prototype Phase"). No literal "Verified" badge and no "Validated" status remains in the HTML; the only "validated" strings left are the disclaimers at `index.html:383` and `:508`.
- **What remains is inside the manuscripts:** the linked `.md` files still assert "state-of-the-art", "proven", "validated" and "definitive superiority" that their own tables and testbeds do not support (is-vTRN accuracy, SyS-Fused scale, vTRN exponential claim, SSR simulation). The three Critical rows are the clearest cases where a linked page contradicts itself or the homepage.
- **The archived manuscripts** (`papers/archive/`, unlinked but publicly served) contain the largest volume of unsupported claims, including a "proof" that a probability exceeds 1. `papers/archive/README.md` already labels their status honestly, but the files themselves are still public, and several carry journal-submission lines and citations with no identifier.
- **Docs are largely accurate:** artifact manifest counts, checksum results, the V12 audit metric table and the CI baseline all check out. The one hard content error is `audit.archived.json` in `docs/omega-v12-artifact.md:23`, which is not in the archive.
- **Residual risk:** line numbers may drift (the tree is being edited concurrently); external repository counts, `full.md` line references and the PDFs' full contents were not verified.
