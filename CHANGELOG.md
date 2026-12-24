# Changelog

## 1.3.0 · 2026-12-24

### Fleet mode

- Added opt-in [Fleet](skills/agent-team/references/fleet.md) for the
  earliest verified finish. Use `$agent-team fleet` in Codex or
  `/agent-team fleet` in Claude Code, Cursor and Grok Build.
- One approval covers the strategy, model pool, worker cap and other
  limits. The lead can reassign, resize and replace workers within those
  bounds. Up to 16 workers can run alongside the leader, subject to lower
  host limits. Integration and review count toward that cap.
- Delegated integration and testing, prioritized the longest dependent
  work and added independent review for risky, complex or uncertain work.
  The lead can slow new starts when reviews or decisions accumulate.

### Standard and shared execution

- Kept [Standard](skills/agent-team/references/standard.md) as the
  cost-first default. It still requires approval of the exact roster.
  A reply combining approval with an edit requires a revised proposal.
- Compared solo, two-person and larger plans, including different splits
  at the same size. Accounted for eligible models, staggered starts,
  slot waits, handoffs, repairs and the leader work saved after integration.
  At similar cost, Standard favors earlier verification, then fewer leader tokens.
- Separated mode guides and shortened client instructions. Workers verify
  locally and report the verdict, version, evidence and exceptions.
  The lead budgets reads and rewrites alongside team input and output.
- Added shared interface tests, clear ownership through repairs and early
  integration checks. Verify preconditions and confirm that tests detect
  the targeted faults. Keep required independent reviews.

### Benchmark lessons and evidence

- Applied [lessons from a modified Mothlight trial](README.md#lessons-from-mothlight)
  to both modes. Overlap independent test preparation with implementation,
  inspect actual output, match results to the delivered revision and repeat
  affected checks. Compare controls and intermediate outcomes. Distinguish
  cached input, new input and output when measuring usage.
- Added [shared handoff guidance](skills/agent-team/references/lessons.md),
  [Fleet comparison cases](benchmarks/agent-team/fleet/README.md) and a
  [single-build protocol](benchmarks/agent-team/mothlight/fleet.md).
- Published [paired skill results](benchmarks/agent-team/README.md) and
  [one-to-four-agent implementation results](benchmarks/agent-team/implementation/README.md)
  with reproducible scoring and an independent-testing comparison.
- Recorded Mothlight studies covering [Astra solo and mixed teams](benchmarks/agent-team/mothlight/README.md),
  [two-person teams](benchmarks/agent-team/mothlight/duo/README.md),
  [revised handoffs and repair trials](benchmarks/agent-team/mothlight/handoffs/README.md)
  and [Claude Code API usage](benchmarks/agent-team/mothlight/claude/README.md).

## 1.2.0 · 2026-12-22

- Made the cheapest capable model the default for each assignable role across all supported clients.
- Added a reason for every model choice and explicit labels for estimates and unknown costs.
- Kept user overrides and approval before substitutions, including upgrades after a failed attempt.

## 1.1.0 · 2026-12-22

- Added Cursor and Grok Build support to Agent Team.
- Documented the different installation paths, model routing and worker permissions for the Agents Window and Terminal UI.
- Expanded the examples to cover research, writing, analysis, design and engineering. Added installation checks for all four clients.

## 1.0.0 · 2026-12-21

- Released Agent Team for Codex and Claude Code.
- Added editable model and responsibility proposals with approval before dispatch.
- Added capacity-aware scheduling, a worked example and package validation.
