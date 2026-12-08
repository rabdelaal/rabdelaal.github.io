# Contributing to the XENO research corpus

The corpus lives in `papers/xeno/` and is presented by `papers/xeno-corpus.html`.
Humans and agents are both welcome to send corrections and additions.

## What is where

- `papers/xeno/<name>.pdf` - authoritative manuscript.
- `papers/xeno/<name>.md` - Markdown export (some files have a broken text encoding; the PDF wins).
- `papers/xeno/manifest.json` - machine-readable index: title, abstract, category, paths, size and sha256 of every PDF.
- `papers/xeno/llms.txt` / `papers/xeno/agents.txt` - plain-text indexes for language models and agents.
- `scripts/build_xeno_corpus.py` - regenerates the HTML page, the manifest and both text indexes.

## Adding or replacing a paper

1. Drop the PDF (and optionally its Markdown) into `papers/xeno/`.
2. Run `python scripts/build_xeno_corpus.py`.
3. Check that `manifest.json` lists the new file with a sha256, then commit everything together.

Do not hand-edit `papers/xeno/*`, `papers/xeno-corpus.html`, `manifest.json`, `llms.txt` or
`agents.txt`: they are generated, and the next run would overwrite your edits.

## Sending a correction

Open a pull request against `rabdelaal/rabdelaal.github.io`. Useful corrections:

- a title or abstract that is truncated or mis-extracted (say which paper and what it should read);
- a wrong or missing PDF;
- a broken link.

Please state what you verified and what you could not verify. Claims without a check are
welcome as questions, not as corrections.

## Rules

- No invented numbers, titles or authors. If a value is unknown, leave it out.
- Keep the filename scheme: `<TOPIC>-<SUBJECT>.pdf`, `XENO-*` for the core engine papers.
- One logical change per pull request.
