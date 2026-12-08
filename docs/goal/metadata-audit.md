# Metadata / SEO audit

Date: 2026-12-08
Scope: all 16 HTML pages (`index.html`, `calculator.html`, `404.html`, 4 `blog/*.html`, 9 `papers/*.html`) plus `sitemap.xml`, `robots.txt`, `README.md`, `LLM.txt`, `humans.txt`.
Method: static inspection of every file; head tags extracted and compared programmatically; JSON-LD and sitemap parsed as JSON/XML; sitemap URLs cross-checked against the filesystem and file mtimes. No network fetching, so live canonicalisation and social-card rendering were not tested.

Base URL assumed: `https://rabdelaal.github.io/`.

## Critical

None found.

## Major

| # | Page | Line | Issue | Evidence | Suggested fix |
|---|------|------|-------|----------|---------------|
| M1 | `papers/vtrn.html`, `ssr-architecture.html`, `ssr-omega.html`, `is-vtrn.html`, `sdrc.html`, `sys-fused.html`, `gepard.html`, `cognitive-resonance.html` | head, lines 4–9 | 8 of 9 paper reader pages have no meta description, no canonical, no Open Graph tags and no favicon. Only `papers/spear.html` has them. All 8 are submitted in the sitemap. | `papers/vtrn.html:4-9` is the whole head: charset, viewport, `<title>vTRN — Romain Abdel-Aal</title>`, stylesheet. No `<meta name="description">`, no `<link rel="canonical">`, no `og:*`, no `rel="icon"`. Compare `papers/spear.html:9-12`, which has favicon, description and canonical. | Copy the `papers/spear.html` head pattern into the other 8 readers: one-sentence description, absolute canonical `https://rabdelaal.github.io/papers/<file>.html`, favicon, `og:title`/`og:description`/`og:type`/`og:url`. |
| M2 | All pages (16/16) | head | No `twitter:*` card tags anywhere, including the homepage that explicitly promotes an X account. | `index.html:22-35` has seven `og:*` tags but no `twitter:card`, `twitter:title`, `twitter:image`. A regex scan of every HTML file returns zero `twitter:` tags. | Add at minimum `twitter:card` (`summary_large_image`), `twitter:title`, `twitter:description`, `twitter:image` to `index.html`, then reuse the block on blog and paper pages. |
| M3 | `calculator.html`, `blog/*.html`, `papers/*.html` (14 pages) | head | Open Graph tags exist only on `index.html`; every other page has none, so shared links render with no title/description/image card. | `calculator.html:4-18`, `blog/index.html:4-18`, `blog/latency-hiding.html:4-18`, `papers/spear.html:4-13` contain no `og:*` property. Only `index.html:27-34` has them. | Add the standard `og:title`, `og:description`, `og:type`, `og:url`, `og:image` block to each page, using the page's own title/description and canonical URL. |
| M4 | `blog/index.html`, 3 blog notes, `calculator.html`, `papers/cognitive-resonance.html` | see evidence | Navigation and footer links point at homepage anchors that no longer exist after the v3 redesign. `index.html` only defines `#top`, `#systems`, `#applied`, `#research`, `#trajectory`, `#labs`, `#notes`, `#contact`. | `blog/index.html:31-35` → `/#about`, `/#skills`, `/#projects`, `/#papers`, `/#timeline`; `blog/index.html:50,92` → `/#papers`; `blog/the-transformer-is-not-the-endgame.html:31,97`, `blog/latency-hiding.html:31,98` → `/#papers`; `blog/astralagi-lessons.html:31,32,78,93` → `/#projects`, `/#papers`; `calculator.html:32,114` → `/#services`, `/#papers`; `papers/cognitive-resonance.html:24` → `/index.html#papers`. None of `about, skills, projects, papers, timeline, services` exists in `index.html` (see its section IDs at lines 167, 282, 370, 512, 573, 629, 668). | Repoint to the current sections: papers/research → `/#research`, projects → `/#systems`, notes → `/#notes`, contact → `/#contact`. Drop links with no current equivalent (`#about`, `#skills`, `#timeline`, `#services`) or map them to the closest section. |
| M5 | `papers/spear.html` | 2 | Declares the page language as French, but the page content is English. | `<html lang="fr">` while the title (line 7), description (lines 10–11) and body are English. Every other page is `lang="en"`. | Change to `<html lang="en">` (or translate the page). |

## Minor

| # | Page | Line | Issue | Evidence | Suggested fix |
|---|------|------|-------|----------|---------------|
| m1 | 15 of 16 pages | head | `theme-color` is set only on the homepage, so mobile browser chrome does not match the site elsewhere. | `index.html:26` `<meta name="theme-color" content="#06090e">`; no other page has it. | Add the same tag (and a light-palette variant if desired) to all pages. |
| m2 | `404.html` | 4–11 | Error page has no `noindex`, no description, no canonical, no Open Graph, no theme-color. | `404.html:4-11` only has charset, viewport, title, icon and two stylesheets. | Add `<meta name="robots" content="noindex">` and a short description; canonical/OG are optional for an error page. GitHub Pages returns a 404 status, so indexing risk is low, but `noindex` makes it explicit. |
| m3 | `papers/cognitive-resonance.html` | 7 | Title is only 19 characters and is the only page without the `— Romain Abdel-Aal` suffix, so it is inconsistent and weakly descriptive. | `<title>Cognitive Resonance</title>` vs e.g. `papers/vtrn.html:7` `<title>vTRN — Romain Abdel-Aal</title>`. | Use `Cognitive Resonance Cascade — Romain Abdel-Aal` (the title used on the homepage, `index.html:491`). |
| m4 | `index.html` | 23–24 | Meta description is 161 characters; search engines typically truncate around 155–160. Rendered title is also ~66 characters, near the SERP limit. | `<meta name="description" content="Applied AI architecture, MCP agent infrastructure, numerical optimization, symbolic regression and independent research. Based in Paris, working internationally.">` (161 chars). | Trim to ≤155 characters, keeping the first clause intact. Optionally shorten the title. |
| m5 | `sitemap.xml` | 79–117 | `lastmod` is `2026-12-08` for every URL, including six binary entries last modified in November. Search engines may distrust the whole `lastmod` set. | `sitemap.xml:79-117` (PDFs and ZIPs) all say `2026-12-08`, while `papers/proof-elasticity.pdf`, `certified-stochastic-inference.pdf`, `vocabulary-horizon.pdf`, `learning-to-prove.pdf`, the two OMEGA ZIPs are mtime 2026-11-28 and `superspear-case-study.pdf` is 2026-11-25. HTML files do match 2026-12-08. | Emit each file's real mtime (or drop `lastmod` for unchanged binaries). |
| m6 | `blog/*.html`, `papers/*.html` (13 pages) | head | No structured data outside the homepage. Blog notes and paper readers have no `Article`/`BlogPosting`/`ScholarlyArticle` JSON-LD. | Only `index.html:38-74` contains `application/ld+json` (a valid `Person` object). A scan of all other pages finds none. | Add a small `BlogPosting` block to each blog note and a `ScholarlyArticle`/`WebPage` block to each paper reader, with `headline`, `datePublished`, `author`, `url`. |
| m7 | `robots.txt` + `docs/` | 1–2 | `docs/` (planning notes such as `docs/goal/PLAN.md`, `docs/account-synergies.md`) is deployed and fully crawlable, yet none of it is in the sitemap. If those files are internal, they are publicly exposed. | `robots.txt:1-2` is `User-agent: *` / `Allow: /`; no `Disallow`. `docs/*.md` exists in the deployable tree and is not listed in `sitemap.xml`. | If `docs/` is not meant to be public, add `Disallow: /docs/` and stop deploying it. If it is public, add it to the sitemap. |
| m8 | `index.html` | 32 | `og:image` has no dimensions or alt text and points at a 400×400 portrait, well below the 1200×630 used by most social previews. | `<meta property="og:image" content="https://rabdelaal.github.io/images/profileromain.jpg">`; the image is 400×400 (see `index.html:133-134`). | Provide a 1200×630 preview image and add `og:image:width`, `og:image:height`, `og:image:alt`. |

## Clean / verified

- `sitemap.xml` is well-formed XML, has 23 unique URLs with no duplicates, and every URL resolves to an existing file. The 404 page is correctly excluded. All indexable HTML pages are present exactly once (`/blog/` covers `blog/index.html`), and all six PDFs plus both artifact ZIPs are listed.
- `robots.txt` allows the whole site and points at the correct sitemap; nothing is accidentally blocked.
- Titles and descriptions are unique across all pages; no duplicates were found.
- Every page has `<meta charset>` and a viewport tag.
- `index.html` JSON-LD parses as valid JSON with plausible `Person` fields (name, url, image, sameAs, jobTitle, worksFor, address, knowsAbout).
- `README.md`, `LLM.txt` and `humans.txt` accurately describe the current site: the 4 preprints, 9 archived manuscripts, 6 flagship system cards and the 3 lab notes all match `index.html`. `README.md` is accurate about the 404 page and the no-build setup. Minor caveat: `README.md:11` says "2 engineering reports" while the homepage's engineering group also lists 2 artifact ZIPs (`index.html:431-442`), which the README mentions separately at line 19.

## Summary

- Critical: 0
- Major: 5 (paper readers missing description/canonical/OG/favicon; no Twitter cards site-wide; no Open Graph off the homepage; stale homepage anchors across blog/calculator/paper pages; wrong `lang` on `papers/spear.html`)
- Minor: 8

Priority: fix M1 and M3 first (they affect 8–14 pages that are already in the sitemap), then M4 (broken navigation), M2 (social previews), M5 (one-line `lang` fix). The sitemap and robots.txt themselves need no structural work; only `lastmod` accuracy (m5) is worth correcting.

Residual risk: this audit is static only. It does not verify how GitHub Pages responds (redirects, trailing-slash handling), whether the canonical host is the actual production host, or how the social cards render on live platforms.
