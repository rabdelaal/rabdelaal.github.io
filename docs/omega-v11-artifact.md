# OMEGA V11 artifact documentation

## Overview

OMEGA V11 ("GROUNDED / OMEGA V11") is a research artifact dated 2026-11-28 covering certified sampling and compute-aware learning experiments. It is experimental research: the archive's own README states it is not peer-reviewed and makes no claim of historical novelty or production LLM acceleration.

The artifact bundles:

- Python experiment scripts and their recorded JSON results.
- A native C kernel (`vocab.c`) for envelope-rejection sampling, plus an audit harness (`vocab_audit.c`) that compares the lazy sampler against dense-weight rejection on identical tapes.
- A compiled WASM proof kernel (`proof.wasm` from `proof_wasm.c`) with a Node.js test (`test_wasm.js`).
- Two reused V10 checkpoints and quantized evaluation arrays under `inputs/`.
- Trained checkpoints for the cost-aware and ROMEL-like experiments.

The eight research sections described in the archive README are: (1) nucleus and top-k certificates, (2) learning expected expert work, (3) envelope rejection sampling, (4) cost-optimal fixed order (offline oracle), (5) speculative composition, (6) deep residual certificates, (7) WASM proof kernel, and (8) a ROMEL-like recurrent prototype.

## Contents

All paths below are relative to `omega_v11/`.

### Entry points and utilities
- `nucleus.py`, `order.py`, `composition.py`, `speculative.py`, `real_vocab.py`, `romel.py`, `train.py` - the V11 experiment scripts.
- `lab.py`, `lm_base.py` - reused V10 utilities (their standalone legacy entrypoints are not to be invoked).
- `requirements.txt` - `numpy==2.3.5`, `torch==2.10.0`.

### Native kernel
- `vocab.c` - the envelope-rejection sampling kernel.
- `vocab_audit.c` - lazy-vs-dense audit harness.
- `vocab.csv` - measured benchmark output (24 data rows plus header: 2 vocabulary sizes x 4 bias regimes x 3 modes).
- `vocab_audit.json` - audit result: `{"shared_tape_comparisons":20000,"fallbacks":31,"violations":0}`.

### WASM proof kernel
- `proof_wasm.c`, `proof.wasm`, `test_wasm.js`, `wasm.json`.

### Recorded results
- `nucleus.json`, `order.json`, `composition.json`, `speculative.json`, `real_vocab.json`, `romel.json`, `wasm.json`, `train.json`, plus the logs `train.log` and `romel.log`.

### Checkpoints and data
- `inputs/char_standard.pt`, `inputs/char_standard.npz`, `inputs/char_balanced_entropy.pt`, `inputs/char_balanced_entropy.npz` - reused V10 checkpoints and quantized evaluation arrays.
- `base_241.pt`, `base_389.pt`, `entropy_241.pt`, `entropy_389.pt`, `expected_241.pt`, `expected_389.pt`, `expected_strong_241.pt`, `expected_strong_389.pt`, `romel_241_0.pt`, `romel_241_1.pt`, `romel_389_0.pt`, `romel_389_1.pt`.

### Integrity
- `SHA256SUMS` - the checksum manifest, 44 entries.

## How to reproduce

From the archive README (Python 3, NumPy 2.3.5, PyTorch 2.10.0+cpu; GCC and Clang with a wasm32 target; Node.js 22):

```sh
pip install numpy torch
python nucleus.py
python train.py
python real_vocab.py
python order.py
python composition.py
python speculative.py
python romel.py
gcc -O3 -march=native -Wall -Wextra vocab.c -lm -o vocab
./vocab > vocab.csv
gcc -O3 -march=native vocab_audit.c -lm -o vocab_audit
./vocab_audit > vocab_audit.json
clang --target=wasm32 -O3 -nostdlib -Wl,--no-entry -Wl,--export=cdf_cert -Wl,--export-memory -Wl,--initial-memory=2097152 proof_wasm.c -o proof.wasm
node test_wasm.js > wasm.json
```

The corpus source is the local Python standard library; file identities and SHA-256 hashes are recorded in `train.json`, so the corpus may vary across Python distributions. The `inputs/` checkpoints are reused, not newly trained.

To check integrity of an extracted copy:

```sh
sha256sum -c SHA256SUMS
```

## Verification performed

Verification run on 2026-12-08:

- **Checksums:** every entry of `omega_v11/SHA256SUMS` matched the extracted files. The manifest contains 44 entries.
- **Native kernel re-run:** `vocab.c` was recompiled with `gcc -O3` and re-run. The 25 rows of the regenerated `vocab.csv` (header plus 24 data rows) match the archived `vocab.csv` in every deterministic column: `vocab`, `regime`, `mode`, `mean_dot_products`, `mean_proposals`, `fallback_rate`, `checksum`. Only `us_per_draw` and `setup_ms` differ, which is expected timing variability on a different machine.
- **Audit re-run:** `vocab_audit.c` was recompiled and re-run, producing exactly the shipped `vocab_audit.json`: 20,000 shared-tape comparisons, 31 fallbacks, 0 violations.

Nothing else was re-executed. The Python experiments, the WASM build and its Node test, and the training runs were not re-run, so their recorded JSON results are reproduced here as archived and are not independently verified.

## Caveats and limits

- **Preliminary research:** the archive's own README describes this as preliminary experimental research, not production software. It has not been peer reviewed.
- **Redistribution rights:** license and checkpoint redistribution rights need author review before reuse.
- **CPU-only:** the work targets CPU execution (PyTorch CPU build; native timing on an AMD EPYC 9V74 single-thread CPU). No GPU result is claimed.
- **Machine-specific timings:** the microsecond and setup-millisecond figures in `vocab.csv` vary with machine and are not portable; only the deterministic columns reproduced.
- **Fixed-shape native kernel:** the native kernel assumes fixed shapes and bounded integer ranges (weight sum and 128-term dot bounds fit int32). It must not be used with unchecked arbitrary inputs.
- **WASM kernel sandboxing:** `proof.wasm` requires the caller to provide valid memory ranges; its memory is not a sandbox against arbitrary invalid pointers.
- **Bounded empirical claims:** the archive explicitly disclaims an end-to-end speedup, exact floating-point softmax equivalence, SIMD benchmark, formal proof-assistant validation, and validation on a pretrained production LLM. Synthetic-benchmark and two-seed training results need external replication.
- **Numerical references, not exact math:** the finite 24-bit random grid and quantized lookup table are explicit numerical references, not the mathematical softmax.
- **Unverified items:** anything not covered by the checksum, kernel, and audit checks above (including the Python experiment results, WASM tests, and training outcomes) is not verified in this documentation.
