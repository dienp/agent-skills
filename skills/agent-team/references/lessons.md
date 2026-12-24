# Lessons from prior work

These observations come from specific Agent Team studies. Use the
ones that fit the current problem. Team size, model mix, tooling and
test conditions can change the tradeoffs.

## Where another worker helps

| Evidence | Question for a new task |
| --- | --- |
| In the order library trials, adding a fourth contributor left the longest module near 13 seconds while median handoff time rose from 10.5 to 20.8 seconds. | Which dependency could this worker actually shorten? |
| A separate test writer in that study reduced visible leader tokens by 35.2% versus solo. Estimated team cost rose 38.7% at the study rates. | Is the constraint leader attention, total spend, delivery time or independent coverage? |
| In one modified Mothlight build, a grader prepared checks for about 208 seconds while two authors worked. The grader saw the game only after submission. | What can a reviewer prepare from stable requirements without compromising independence? Overlap alone cannot establish time saved. |

## When a pass or failure is misleading

| Evidence | Check worth considering |
| --- | --- |
| Nineteen of twenty order suites missed a final accounting error that deducted leftover stock for a blocked order. | Follow partial success with rejection. Inspect retained state as well as the returned error. |
| Shared Mothlight tests caught all 12 targeted simulation faults but missed all three disconnected mute keys. | Try a runnable example through both sides of an interface, then exercise the actual input path. |
| An apparent damage failure began with 0.943 seconds of protection left. A menu sample also missed powers available across full runs. | Verify starting conditions, transitions and sampling scope before ordering a repair. Preserve the initial finding and record the follow-up. |
| Desktop handoffs looked clear while phone choices clipped or overlapped. In the modified build, a 360-pixel-wide screenshot revealed missing text after the interaction test passed. | Inspect a representative constrained view while changes are still inexpensive. A small artifact can pinpoint a defect. |
| Both stationary controls lost in the modified build, yet reached the boss and survived about 73 seconds. | Compare controls and intermediate milestones when identical final outcomes could mask different behavior. |

## Handoffs and measurement

- A late edit in the modified build left one signoff stale. Capture the
  tested revision or file hashes with a verdict. Match results to the
  candidate and repeat checks affected by local edits.
- In three Mothlight repairs, the original author restored exact values
  each time. The extra acceptance step made that path slower overall.
  Weigh retained context against the round trip and specify exact values
  when they matter.
- Full-file rewrites erased much of the saving from fewer source reads.
  Compare the size of a focused patch with the whole replacement. Track
  leader output as well as input, and distinguish leader from team totals.
- Most leader input in the modified build was cached. Separate cached
  and new input within total input when observable. Visible text counts,
  session counters and account charges are different measures.

## Passing on a finding

A useful note identifies the conditions, observation, evidence and next
decision it might change. Distinguish measurements from estimates. Use
an authorized handoff or the reply, omit private material and keep prior
results out of blind reviews. Recheck changed inputs. A finding cannot
authorize a future action.
