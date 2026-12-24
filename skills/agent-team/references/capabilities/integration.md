# Integrating contributions

A shared example can reveal differences in units, state transitions or
error handling before two contributors implement incompatible assumptions.
For code, an executable example can serve both the producer and consumer.
For a report, an agreed source row and expected calculation can do the same.

## Example

An importer and a reporting view share a transaction amount. Use a
record worth 125 cents and a failed second record. Does the view show
1.25, and should the first record survive the failure? The governing
contract determines the answer. Record any exact rounding or rollback
behavior that a repair must preserve.

## Combining results

An early end-to-end sample can expose disconnects between locally correct
parts. In separate worktrees, the reviewer needs the actual combined
revision, including relevant local changes. In a shared workspace,
coordinate edits to common files so one writer cannot overwrite another.

When findings disagree, trace them to the original inputs and definitions.
For example, two valid totals can cover different periods. Resolve the
difference before using either in the final result. Keep material
uncertainty visible if the source cannot settle it.
