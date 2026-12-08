"""Build papers/xeno-corpus.html from the PDFs copied into papers/xeno/.

Titles and abstracts are read from each PDF itself (pymupdf), because the
companion .md exports have a broken text encoding. Grouping is by filename
prefix. Idempotent: rerun after adding a PDF.

usage: python scripts/build_xeno_corpus.py
"""
import html
import os
import re
from urllib.parse import quote

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "papers", "xeno")
OUT = os.path.join(ROOT, "papers", "xeno-corpus.html")


def clean(s):
    s = s.replace("\u00ad", "")
    return re.sub(r"\s+", " ", s).strip()


def md_title(stem):
    p = os.path.join(SRC, stem + ".md")
    if os.path.exists(p):
        with open(p, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                line = line.strip()
                if line.startswith("# "):
                    t = clean(line[2:])
                    if "\ufffd" not in t and "\u01f8" not in t and len(t) >= 8:
                        return t
                    break
    return stem.replace("-", " ").replace("_", " ")


def extract(pdf):
    doc = pymupdf.open(pdf)
    text = " ".join(clean(l) for l in doc[0].get_text().splitlines())
    doc.close()
    m = re.search(r"Abstract\s*(?:\(r\S*\))?\s*(.{40,})", text, re.I)
    abstract = clean(m.group(1)) if m else ""
    if "\ufffd" in abstract:
        abstract = ""
    if len(abstract) > 280:
        abstract = abstract[:280].rsplit(" ", 1)[0] + "\u2026"
    return abstract


def group_of(stem):
    if stem.startswith("XENO-"):
        return "XENO papers"
    if stem.startswith("XPv4"):
        return "XPv4 \u2014 exact evaluation"
    return "Applied & domain papers"


def main():
    files = sorted(f for f in os.listdir(SRC)
                   if f.lower().endswith(".pdf") and not f.startswith("submission-roadmap"))
    groups = {}
    seen = {}
    for f in files:
        stem = f[:-4]
        title = md_title(stem)
        abstract = extract(os.path.join(SRC, f))
        seen[title] = seen.get(title, 0) + 1
        groups.setdefault(group_of(stem), []).append([title, abstract, stem])
    dup = {t for t, n in seen.items() if n > 1}
    for items in groups.values():
        for it in items:
            if it[0] in dup:
                it[0] += f" ({it[2]})"

    order = ["XENO papers", "XPv4 \u2014 exact evaluation", "Applied & domain papers"]
    cards = []
    for g in order:
        if g not in groups:
            continue
        cards.append(f'<h2 class="xgroup">{html.escape(g)} '
                     f'<span class="xcount">{len(groups[g])}</span></h2>')
        for title, abstract, stem in groups[g]:
            pdf = quote(stem + ".pdf")
            md = quote(stem + ".md")
            tag = stem.split("-")[0] if stem.startswith("XENO") else ("XPv4" if stem.startswith("XPv4") else "paper")
            cards.append(f'''<article class="xcard" data-text="{html.escape((title + " " + abstract).lower(), True)}">
  <div class="xtag">{html.escape(tag)}</div>
  <h3><a href="xeno/{pdf}" target="_blank" rel="noopener">{html.escape(title)}</a></h3>
  <p>{html.escape(abstract)}</p>
  <div class="xlinks"><a href="xeno/{pdf}" target="_blank" rel="noopener">PDF</a><a href="xeno/{md}">Markdown</a></div>
</article>''')

    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>XENO research corpus \u2014 Romain Abdel-Aal</title>
<link rel="stylesheet" href="/styles/main.css">
<link rel="icon" href="/images/profileromain.jpg" type="image/jpeg">
<meta name="description" content="The XENO research corpus: {len(files)} manuscripts on exact compression, bounded retrieval and compressed-domain systems.">
<link rel="canonical" href="https://rabdelaal.github.io/papers/xeno-corpus.html">
<style>
  .corpus-wrap {{ max-width: 1100px; margin: 0 auto; padding: 0 var(--space-lg, 1.5rem) 5rem; }}
  .corpus-head {{ padding: 3rem 0 1.5rem; border-bottom: 1px solid rgba(128,128,128,.25); }}
  .corpus-head h1 {{ font-size: clamp(1.8rem, 4vw, 2.8rem); margin: 0 0 .5rem; }}
  .corpus-head p {{ max-width: 60ch; opacity: .75; margin: 0; }}
  .corpus-bar {{ display: flex; flex-wrap: wrap; gap: .8rem; align-items: center; margin: 1.4rem 0 .5rem; }}
  .corpus-bar input {{ flex: 1 1 240px; padding: .6rem .9rem; border-radius: 8px; border: 1px solid rgba(128,128,128,.4); background: transparent; color: inherit; font: inherit; }}
  .corpus-bar a {{ font-size: .85rem; opacity: .8; }}
  .xgroup {{ margin: 2.4rem 0 .8rem; font-size: 1.15rem; letter-spacing: .02em; }}
  .xcount {{ font-size: .8rem; opacity: .55; font-weight: 400; }}
  .xgrid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 1rem; }}
  .xcard {{ position: relative; border: 1px solid rgba(128,128,128,.25); border-radius: 12px; padding: 1.1rem 1.2rem; display: flex; flex-direction: column; gap: .5rem; transition: border-color .15s, transform .15s; }}
  .xcard:hover {{ border-color: rgba(180,60,40,.6); transform: translateY(-2px); }}
  .xtag {{ font-size: .68rem; letter-spacing: .08em; text-transform: uppercase; opacity: .55; }}
  .xcard h3 {{ margin: 0; font-size: 1.02rem; line-height: 1.3; }}
  .xcard h3 a {{ color: inherit; text-decoration: none; }}
  .xcard p {{ margin: 0; font-size: .86rem; line-height: 1.45; opacity: .72; }}
  .xlinks {{ display: flex; gap: 1rem; margin-top: auto; padding-top: .4rem; font-size: .8rem; }}
  .xlinks a {{ text-decoration: none; border-bottom: 1px solid rgba(180,60,40,.5); }}
  .corpus-empty {{ display: none; padding: 2rem 0; opacity: .6; }}
</style>
</head>
<body>
<div class="bg-gradient"></div>
<div class="bg-noise"></div>
<header class="paper-header">
  <div class="container">
    <a href="/" aria-label="Go to homepage">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
      Back
    </a>
    <nav style="display:flex;align-items:center;gap:var(--space-md);">
      <button id="theme-toggle" type="button" class="theme-toggle" aria-label="Toggle theme">\u25d1</button>
    </nav>
  </div>
</header>
<main class="corpus-wrap">
  <div class="corpus-head">
    <h1>XENO research corpus</h1>
    <p>{len(files)} manuscripts on bit-exact compression, bounded exact retrieval,
    compressed-domain systems and the mathematics behind them. Sources and
    implementations live in the <a href="https://github.com/bahira/bahira" target="_blank" rel="noopener">bahira</a>
    and <a href="https://github.com/bahira/xeno-2765" target="_blank" rel="noopener">xeno-2765</a> repositories.</p>
  </div>
  <div class="corpus-bar">
    <input id="xsearch" type="search" placeholder="Filter by title or abstract\u2026" aria-label="Filter papers">
    <a href="https://github.com/bahira/bahira" target="_blank" rel="noopener">bahira \u2197</a>
    <a href="https://github.com/bahira/xeno-2765" target="_blank" rel="noopener">xeno-2765 \u2197</a>
  </div>
  <p class="corpus-empty" id="xempty">No paper matches that filter.</p>
  {chr(10).join(cards)}
</main>
<script>
  const q = document.getElementById('xsearch');
  const cards = [...document.querySelectorAll('.xcard')];
  const groups = [...document.querySelectorAll('.xgroup')];
  q.addEventListener('input', () => {{
    const v = q.value.trim().toLowerCase();
    let shown = 0;
    cards.forEach(c => {{
      const hit = !v || c.dataset.text.includes(v);
      c.style.display = hit ? '' : 'none';
      if (hit) shown++;
    }});
    groups.forEach((g, i) => {{
      // hide a group heading when no card below it up to the next heading is visible
      let node = g.nextElementSibling, any = false;
      while (node && !node.classList.contains('xgroup')) {{
        if (node.classList.contains('xcard') && node.style.display !== 'none') any = true;
        node = node.nextElementSibling;
      }}
      g.style.display = any ? '' : 'none';
    }});
    document.getElementById('xempty').style.display = shown ? 'none' : '';
  }});
</script>
<script src="/scripts/theme.js"></script>
</body>
</html>
'''
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(page)
    print(f"wrote {OUT}: {len(files)} papers in {len(groups)} groups")


if __name__ == "__main__":
    main()
