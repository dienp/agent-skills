# Lessons for both modes

Use evidence from comparable work to improve estimates and checks.
Standard still optimizes cost within constraints. Fleet still optimizes
verified delivery time. These examples come from the Agent Team
benchmarks and describe specific runs.

| Observation | Decision to reconsider |
| --- | --- |
| In the order library trials, a fourth contributor left the longest module near 13 seconds while median handoff time rose from 10.5 to 20.8 seconds. | Split the bottleneck or improve verification. Extra workers on shorter branches can add waiting. |
| Nineteen of twenty suites missed the same error after a rejected operation. | Test a partial success followed by rejection. Check retained state as well as the returned error. |
| Desktop checks missed clipped phone choices. In one modified Mothlight Fleet build a passing interaction test still showed missing text in a 360 px screenshot. | Inspect one high-risk rendered state early. Send the small example to its owner before reading the implementation. |
| With three worker slots, an isolated grader prepared checks for about 208 seconds while two owners built the game. | Compare overlapping preparation with a later reviewer start. Keep blind grading gated on the frozen submission. Overlap alone cannot establish time saved. |
| A late integration edit left one owner's passing result on an earlier version. | Attach the tested revision or file hashes to each result. Match them before delivery and repeat affected checks only. |
| Both stationary controls lost but survived to the boss after about 73 seconds. | When identical endpoints can hide different behavior, compare time and intermediate milestones against a control. |
| Sending whole files again consumed much of the saving from fewer source reads. In the Fleet build most leader input was cached. | Compare patches with rewrites. Report new input, cached input and output separately when available. Avoid comparing session totals with visible text counts. |

## Carry a finding forward

When a finding changes the next decision, give one short note with the
**condition, observation, evidence and next action**. Include the mode
and relevant limits. Distinguish a measured result from an estimate.
Omit sensitive data, transcripts and stale or duplicate notes.

“Fleet, three slots. Invoice imports with blank IDs reached the
writer. The rollback test exposed partial rows. Next time check storage
after a rejected import before parallelizing importer changes.”

Use an existing authorized project handoff when it is in scope. Otherwise
leave the note in the final response for reuse. Do not create a memory
store, change the installed skill or write into a read-only project.
In either mode, use only relevant notes available in context or the
project handoff. Recheck changed inputs and retire contradicted advice.
A past result cannot replace a current check, model permission or approval.
