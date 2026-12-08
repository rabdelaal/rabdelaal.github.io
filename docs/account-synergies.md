# Account synergies: `bahira` and `rabdelaal`

Snapshot: 2026-12-08. Counts and repository lists change; treat them as a snapshot, not a contract.

The same author publishes under two GitHub accounts, and the site links both
identities (`sameAs` in the structured data on `index.html`):

- **https://github.com/bahira** — 155 repositories as of the snapshot. This is the
  research and engineering account: the XPv4 "page hierarchy" family (C, MIT),
  the XENO family, the SPEAR implementations and the MCP tooling.
- **https://github.com/rabdelaal** — 13 repositories. This is the publishing and
  smaller-projects account: the personal site (`rabdelaal.github.io`), a set of
  forks, and small standalone projects.

Nothing below is a demonstrated result. The mapping between a repository and an
OMEGA/GROUNDED concept is an **idea or hypothesis** unless a paper states it.

## The two accounts at a glance

| Account | Role | Representative repositories |
|---|---|---|
| `bahira` | Research, kernels, experiments | `proof-elasticity`, `omega-inference`, `superspear`, `SpearVM`, `spear-unified`, `frankenspear`, `browser-bot-mcp`, `pomerado`, the XPv4 family, the XENO family |
| `rabdelaal` | Site, forks, small projects | `rabdelaal.github.io`, forks (`superspear`, `pequalnp-proofs`, `open-math-agents`, `DeepSeek-OCR`, `TinyRecursiveModels`, `mm-cot`), `ssr`, `ASI`, `AudioSaaS`, `traffic`, `myfly`, `improved-react-project` |

## How the accounts connect to each other

1. **`superspear` exists on both.** It is maintained on `bahira` and forked on
   `rabdelaal`. The fork is the simplest concrete bridge: the site links both
   identities, and the same repository appears under each.
2. **The site is the public index.** `rabdelaal.github.io` carries the papers,
   the artifact notes and links to the `bahira` repositories. The publishing
   account is where the research is presented; the research account is where it
   is built.
3. **Forks carry intent.** `pequalnp-proofs` on `rabdelaal` is a fork, not an
   original repository. Its presence signals interest in the proof side of the
   programme rather than a shipped result.

## Thematic connections to GROUNDED / OMEGA

| Public repository or family | OMEGA / GROUNDED topic | Connection (hypothesis) |
|---|---|---|
| XPv4 exact branch-and-bound over partitions | Proof Elasticity exact certificates; top-k/nucleus support certificates | Both search a structured space exactly and need a checkable certificate for the result. XPv4's partition search could serve as an exhaustive reference for small support sets. |
| `xpv4-kvrouter`, `xeno-kv`, `xeno-moe` | Certified Stochastic Inference (bounded output ensembles); Vocabulary Horizon (envelope sampling) | Routing and compressing KV/MoE state changes which tokens are reachable. Bounding that change is exactly what an output ensemble bound needs. |
| `xeno-exact-numerics` | OMEGA's discipline of explicit integer references versus floating point | Exact integer arithmetic makes a reference computation reproducible; the OMEGA papers prefer an explicit reference over an approximate float baseline. |
| XENO weight compression (`xeno-2765`, `xenocodec`, `xeno`) | Distributing OMEGA checkpoints and artifacts | Compressed weights are a practical way to ship checkpoints; the V11/V12 artifact archives already gate redistribution on licensing review. |
| `SpearVM`, `superspear`, `spear-unified`, `frankenspear` | SPEAR paper; VAEKTOR AVX2/WASM numerics | SPEAR is the symbolic-policy line; VAEKTOR is the numerics backend. The VM is where a policy representation meets a portable execution target. |
| `browser-bot-mcp`, `pomerado` | MCP agent infrastructure referenced on the site | These are the tooling that lets an agent act outside the chat: browser control and a command layer. |
| `pequalnp-proofs` (`rabdelaal`, fork) | Formal proof ambitions of Proof Elasticity | A formalization sandbox for the claims that are currently prose or informal arguments. |
| `ssr` (`rabdelaal`) and `prototype-modular-nn` / `papers-analysis` (private, `bahira`) | The SSR/vTRN archive | Public and private halves of the same line of work: the papers on the site are the published face, the private repositories the working notes. |

The two research repositories, `proof-elasticity` and `omega-inference`, are the
most direct link between the accounts and the published papers. Everything else
is supporting machinery or a related line of work.

## Concrete next steps

1. **Make `superspear` canonical in one place.** Pick an upstream account,
   document the other as a mirror, and put the same one-line note in both
   READMEs. This removes the ambiguity of two copies.
2. **Link the exact-search code from `proof-elasticity`.** Add a short
   "implementation notes" section pointing at the XPv4 exact branch-and-bound
   repositories as a brute-force reference for small certificate searches.
3. **Reproduce one bounded claim end to end.** Take a small OMEGA artifact,
   compress or re-encode it with a XENO tool, and publish the size and the
   accuracy delta with the exact commands. One honest number is worth more than
   a broad claim.
4. **Triage `pequalnp-proofs`.** List which Proof Elasticity claims can be
   formalized now, which need better definitions, and which are out of scope.
5. **Cross-reference from both profiles.** Add the site's research-repos page to
   the profile READMEs of both accounts so a visitor lands on the same map from
   either identity.

## Caveats

- Repository counts and contents were verified only on the snapshot date.
- Private repositories cannot be inspected publicly; their role is inferred
  from the naming given here.
- The connections above are thematic. No paper claims that a specific
  repository implements a specific OMEGA component.
- This is preliminary research. Nothing here is peer-reviewed.
