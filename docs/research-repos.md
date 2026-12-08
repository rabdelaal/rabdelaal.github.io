# Research Preprints and Public Repositories

This page maps the preprints published on the site (PDFs in `papers/`) to their public GitHub repositories. All repository details below were verified on 2026-12-08.

## Mapping

| Paper | Repository | What is there | Status |
| --- | --- | --- | --- |
| Proof Elasticity | https://github.com/bahira/proof-elasticity | `paper/` (PDF + LaTeX), `omega_v6/` (scripts, shipped results, logs, audit, `recheck/` independent re-execution), `Proof_Elasticity_Research_Artifact_v1.zip`, `CITATION.cff`, `.zenodo.json`, `NOTICE`, `LICENSE`, `RELEASE_CHECKLIST.md`, `RELATED_WORK.md` | Public, Apache-2.0 |
| Certified Stochastic Inference | https://github.com/bahira/omega-inference | Pure-Python reference library (stdlib only, Python >= 3.10): `src/omega_inference/core.py` (`AffineModel`/`certify`/`verify`, `acquire`, `erasure_resistant`, `expert_argmax`, `cdf_cert`/`support_cert`/`envelope_sample`), `tests/`, `benchmarks/` (including `learned_head.c/.py` and `EXTERNAL_MODEL_PROTOCOL.md`), `demo/` (browser WASM CDF verifier), `papers/` (LaTeX), `pyproject.toml`, `CITATION.cff`, `NOTICE` | Public, Apache-2.0 (code home) |
| Vocabulary Horizon | https://github.com/bahira/omega-inference | Same library as above; this repository is the code home for the paper | Public, Apache-2.0 (code home) |
| Learning to Prove | — | No public artifact in the material available | Not available |

For SPEAR-adjacent symbolic kernels, see https://github.com/bahira/superspear (public, MIT); https://github.com/rabdelaal/superspear is a fork on the second account.

## Reported results

The README of `proof-elasticity` reports:

- 892 held-out examples with 40.80 / 34.80 / 41.77% read savings.
- 55,440 verified decisions over 240 streams.
- Lazy repair with 10.31–23.42x fewer reads than fresh acquisition.
- 70,862 deletion checks.
- 43,740 arbitrary-precision verifier checks.

Scope note from the repository: the certificates guarantee agreement with the reference classifier, not truth. The reported changes are simulated, and the savings are counted in reads, not latency.

## Gaps

- **Learning to Prove**: no public artifact in the material available.
- **VAEKTOR**: a report exists, but there is no delivered code repository yet.

## Peer review

None of this work is peer reviewed.
