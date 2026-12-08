# OMEGA V12 Research Artifact

## Overview

OMEGA V12 is a CPU-only research laboratory in the GROUNDED/OMEGA programme. It studies joint
certified sampling and envelope-aware distillation for router-conditioned mixture-of-experts
decoding. The artifact is a snapshot of preliminary research experiments: code, JSON results,
logs, trained-head checkpoints and hashed inputs, accompanied by a research note describing the
theorems, methodology and limitations.

This is not a production release. The work is not peer reviewed, and it makes no claim about
industrial LLMs, GPU performance or historical novelty.

## Contents

The archive (`v12`) contains:

- **Documentation**: `README.md` (how to run), `RESEARCH_NOTE.md` (theorems, methodology, limits).
- **Programs**: `joint.py` / `joint.c` (native learned-head sampling), `audit.py` (integer audit),
  `temporal.py` (synthetic temporal envelopes), `trace.py` (learned-state envelopes),
  `learn.py` (envelope-aware distillation).
- **Results**: `joint.json`, `audit.json`, `temporal.json`, `trace.json`, `learn.json`,
  `joint_learned.json` (plus `audit.archived.json`, a preserved copy of the archived audit).
- **Logs**: one `.log` per script for the archived run.
- **Checkpoints**: eight trained students, `char_{standard,balanced_entropy}_lambda_{0,0.005,0.02,0.08}.npz`.
- **Inputs**: `inputs/` with the V10 base checkpoints (`char_standard.{npz,pt}`,
  `char_balanced_entropy.{npz,pt}`).
- **Integrity**: `SHA256SUMS.json`, a manifest of 32 file entries with their SHA-256 digests.

### What the research note covers

**Joint expert/vocabulary refinement.** The reference is a discrete quantized model: integer
gates weight bounded expert scores, and a monotone integer lookup function turns the weighted
score into a target weight. The note proves that drawing a token from an upper-envelope proposal
and then refining the score interval expert by expert agrees exactly with fully evaluating the
proposal. Accept, reject or refine decisions follow from the interval bounds. A finite rejection
cap falls back to an exact dense draw, and the note shows this preserves the target law rather
than relying on an unbounded loop. Reusing hidden activations across proposals is the practical
payoff.

**Temporal envelopes (including the negative learned-state result).** For an affine score with
an anchor and a radius, Hölder's inequality gives exact fixed envelopes valid for every input
state in the ball. On a synthetic 32,768-row integer head this works: paired rejection and dense
reference matched all 5,120 draws. On real successive windows of trained GRUs (`trace.py`) the
result is negative: gate drift and hidden/output box propagation widen the intervals enough that
almost every step requires an anchor rebuild (at least 98% after rounding). The synthetic success
therefore cannot be extrapolated to these trained models, and no temporal speed gain is claimed
for real models.

**Envelope-aware distillation.** With a frozen encoder/router, the student minimizes
teacher-to-student KL plus a penalty on the log expected proposal count, where the acceptance
term is derived from the differentiable upper envelope. Only expert heads are distilled (180
AdamW steps, batch 128). For example, at lambda 0.005 on the balanced model, perplexity moved
from 12.756 to 12.759, average TV was 0.00818, acceptance rose from 0.09716 to 0.15341 and mean
proposals fell from 14.365 to 9.608. Higher lambda lowers proposal counts further but increases
divergence from the teacher. Exactness applies to each newly trained model, not the old teacher.

## How to reproduce

Requires Python 3, NumPy, PyTorch (CPU) and GCC. Inputs are local V10 checkpoints and V11
quantized data; no internet access is needed. From the archive directory:

```
python joint.py
python audit.py
python temporal.py
python trace.py
python learn.py
python joint.py --learned
```

Each script overwrites its own JSON result; the provided logs correspond to the archived run.
Timing variability is expected between machines. Do not use the fixed-shape native kernel with
unchecked arbitrary inputs.

## Verification performed

Verified on 2026-12-08:

- Every entry of `SHA256SUMS.json` matched the extracted files. The manifest has 32 entries.
- Running `python audit.py` from a clean copy regenerated `audit.json` exactly. The regenerated
  result was:

  | metric | value |
  | --- | --- |
  | router_configs | 18000 |
  | completion_checks | 489645 |
  | threshold_checks | 5875740 |
  | interval_transitions | 1468935 |
  | fallback_exact_cases | 1000 |
  | violations | 0 |

  The regenerated values match the archived `audit.json` exactly.

No other experiment was independently re-run for this document. Claims from `joint.json`,
`temporal.json`, `trace.json`, `learn.json` and `joint_learned.json` are as reported in the
research note and were not verified here.

## Caveats and limits

- **Preliminary and unreviewed.** These are preliminary CPU experiments. They are not peer
  reviewed.
- **No production-scale claim.** There is no validation on a production LLM and no GPU
  validation; the programme has not tested an external pretrained LLM, production GPUs, formal
  proof assistants, or measured energy.
- **Audit is not a proof.** The integer audit is an independent Python implementation that
  enumerates configurations and checks identities. It is not a formal proof-assistant proof.
- **Kernel scope.** The native C kernel is a fixed-shape research kernel, not a validated API for
  arbitrary untrusted inputs. Integer intermediates are bounded for the tested ranges only; there
  is no general overflow proof. SplitMix64 is not a cryptographic RNG.
- **Head-only results.** Reported speedups are head-only and do not claim equivalence to the
  original floating-point probabilities. Timings are machine- and implementation-specific.
- **Hyperparameter selection.** The distillation test grid is exploratory; the best lambda is not
  an independently selected hyperparameter, and there are no confidence intervals. Full
  new-model training, larger datasets, optimized BLAS comparisons, native end-to-end generation
  and additional seeds remain open.
- **Redistribution.** The artifacts contain prior checkpoints and held-out arrays. License and
  checkpoint redistribution rights need author review; review author attribution and
  third-party terms before redistributing.
