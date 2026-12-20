# Working protocol (project preference)

For non-trivial work, default to this protocol:

1. **Document everything.** Write findings, decisions, test results and caveats to files
   (under `docs/` or next to the material), not only in the chat. State what was verified,
   what was not, and the residual risk.
2. **Swarm wide tasks.** When the work has several independent parts (audits, multi-file
   documentation, repository surveys, parallel reviews), decompose it into non-overlapping
   workstreams and run them as parallel subagents.
3. **Review the swarm's output.** Read and correct every delivered document before
   accepting it; never publish unverified numbers.
4. **Keep it lazy where it matters.** For a small single-file edit or a safety-critical
   change, work directly instead of swarming: the protocol must not add overhead or risk.
5. **No irreversible action without approval.** Never push, publish, create public
   repositories or upload artifacts without explicit confirmation.
6. **End every reply with 1 concrete next action.** One line, at the bottom: what to do next,
   done as "**Prochaine action :** ...".
