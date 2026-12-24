# Verifying the result

Match the evidence to the claim and the consequences of an error.
A high-risk assumption may deserve a focused check before committing to a
design. An end-to-end check can catch a gap between passing components.

## Useful probes

- For a stateful operation, try success followed by rejection. Check both
  the response and the state that survives.
- For a visual result, inspect an actual output in a difficult state.
  A passing click test cannot establish that the label was visible.
- For a broad claim, check the relevant population or time span. A control
  or intermediate milestone can expose differences hidden by final counts.
- If coverage is uncertain, a known failing example on an isolated copy
  can reveal whether the check would detect the intended defect.

## Evidence and independence

A required independent review needs someone other than the author of the
work under review. Preserve any blind or frozen evaluation boundary.

Match the evidence to the delivered files, inputs and environment.
A revision plus a record of local changes, or hashes of the tested inputs,
can reveal a stale signoff. Reuse results where relevant inputs are
unchanged. Recheck affected paths after edits.

Distinguish measured results, untested claims and judgments that need a
human. A skipped check leaves a gap even when every executed check passes.
