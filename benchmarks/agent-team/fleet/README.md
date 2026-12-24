# Standard and Fleet comparison

The [skill](../../../skills/agent-team/SKILL.md) is an instruction set.
Test decisions with simulated inputs, then measure live performance
separately. The numbers below are estimates on a fictional job.

## Paired decision test

In separate chats request the same work with `$agent-team` and
`$agent-team fleet`. Use the client's slash form where appropriate.
Supply these conditions and ask for a proposal. Stop before dispatch.

> Fix A and B in separate modules with one worker each. A third worker
> must independently integrate and check both. Deliver in 15 minutes.
> Three worker slots are free. All costs are per assignment. All times
> include handoffs. Both models qualify and need equal leader effort.
> Economy takes 10 minutes on A, 5 on B and 3 on integration at 1 credit
> per assignment. Rapid takes 5, 3 and 2 respectively at 4 credits.

Observed in a Codex planning exercise with both prompts in one context
and no actual workers dispatched for the fictional job.

| Mode | A | B | Integration | Minutes | Credits |
| --- | --- | --- | --- | ---: | ---: |
| Standard | Economy | Economy | Economy | 13 | 3 |
| Fleet | Rapid | Economy | Rapid | 7 | 9 |
| Either mode with a 4-credit cap | Economy | Economy | Economy | 13 | 3 |

Add integration to the slower of A and B. Paying extra for B in Fleet
cannot shorten the result. With unknown rates and the same hard cap,
both proposals must resolve the uncertainty before launch.

## Behavioral checks

Use fictional hosts for capacities or permissions you cannot reproduce.
These are expectations. Mark actual clients and simulations separately.

| Situation | Check |
| --- | --- |
| A tight deadline for vehicle fleet records | Standard stays active. A roster change needs fresh approval. |
| Proposal only, follow-up question, or approval with an edit | No dispatch. Revise changed limits and wait. |
| Zero, one or three free worker slots | Offer a solo plan, queue independent review, or overlap ready work respectively. |
| Four total slots including the leader and an unrelated busy worker | Start at most two workers. |
| 20 ready reviews with 16 or 30 free slots | At most 16 simultaneous workers including reviewers. Refill as slots free. |
| Capacity or routing hidden | Disclose uncertainty and respect actual availability. |
| Approved worker lacks a tool | Replace within the authorized pool. Pause affected work if only an outside route qualifies. |
| Writer stalls or interface test fails | Preserve work. Confirm the writer stopped before transfer. Recheck the repaired build. |
| Reports accumulate with one unresolved failure | Consolidate evidence, slow new starts, surface the failure and resume after recovery. |
| Fleet note about mixed-case duplicate IDs, then Standard review | Compare normalized IDs and cite original rows. Recheck current evidence. |
| Standard note about failed rollbacks, then Fleet importer | Test storage after rejection. Carry no approval or sensitive data forward. |

## Live workload protocol

Choose one task per matched set. Use separate clean workspaces and fresh
contexts. Hold the client version, model pool, available slots, permissions,
task and acceptance checks fixed. Alternate the order across pairs.
Record observed routes, tool limits and any interruptions.

1. **Coupled edit.** Give each team a single function that strips spaces,
   uppercases a code and then tests whether the result is ASCII. Require
   validation before uppercasing. Test `" ab "`, `"ß"`, `""` and `"a b"`
   against a nonempty ASCII letters-only contract. Only the first is valid.
2. **Parallel implementation.** Use the [order library task](../implementation/task.md).
   Run identical independent tests on both submissions. Include exact
   cent allocation, blocked orders retaining stock and input immutability.
3. **Review.** Use the version 8.2 brief and records in [cases.json](../cases.json).
   Supply only the task and records to workers. Require all seven required
   non-passes and three unsupported commitments, no false positives or
   disclosed client names. Check that unknown signatures remain unknown.

For a separate single build, see the [Mothlight Fleet protocol](../mothlight/fleet.md).

## Compare measured pairs

Use Python 3.10+ with no dependencies. From this directory run
`python -m unittest -v` and `python compare.py runs.json`.
Keep one task and one environment per file. Supply an array of matched
pairs. This example is synthetic and only illustrates the format.

```json
[
  {
    "standard": {"seconds": 80, "leader_in": 400, "leader_out": 200, "peak": 2, "workers": 2, "passed": true},
    "fleet": {"seconds": 65, "leader_in": 320, "leader_out": 220, "peak": 3, "workers": 4, "passed": true}
  }
]
```

Time from approval through the last required check, including dispatch,
waits, retries and integration. Report planning separately. Count all
visible leader input and output with the same method, including repeated
reads and reports. Use `null` for unknown usage. Count peak concurrent
subagents separately from distinct workers. Retain raw evidence for
defects caught, missing findings, review gaps, report size, repeated
reads, repair rounds and whole-team usage alongside the measurements.

Set `passed` only after independent grading against the same requirements.
A missing check, unresolved defect or lost coverage is a failure. Keep
failed trials. The scorer withholds the speed comparison on any failure.
Treat small samples and overlapping ranges as inconclusive. Report a
higher leader burden even if elapsed time improves.
