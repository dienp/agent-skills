# Agent Team examples

Give the lead a task. Use `$agent-team` in Codex or `/agent-team` in
Claude Code, Cursor and Grok Build. The replies below are illustrative.
The lead can adapt the work to the project and the client's permissions.

## Create something from scratch

```text
$agent-team Build a browser game from scratch where I run a lighthouse, guide ships through storms, and uncover the stories of the wrecks below.
```

One possible split is for the lead to prototype steering a beam while
a collaborator develops the coastline and ship silhouettes. A first
playable scene can reveal whether a player sees the reef in time.
If the timing is hard to judge, the next useful step might be a play
check instead of more artwork. The deliverable is a playable game.

## Plan an existing task

If you have already described a change, refer to it directly.

```text
$agent-team Plan the work I described above.
```

In your client's Plan mode, you can also give just the task.

```text
$agent-team Migrate our billing API to v2.
```

A planning reply might read as follows.

> **Billing migration**
>
> Map current calls and compare retry semantics. A reviewer can look
> for missing refund and duplicate-charge tests in parallel.
>
> If the provider supports both versions, use a feature flag to switch
> a small group first. Verify that retrying a successful request creates
> no second charge. Test rollback before expanding the rollout.
>
> **Open question** — Can both versions use the same idempotency keys?
>
> No files changed.

Planning can include read-only help when the client and the user allow
it. If you also want to approve the team before anyone joins, say so.

```text
$agent-team Propose a team for the billing migration. Wait for my approval before delegating.
```

Here the lead can describe responsibilities and dependencies, then
waits. A request to explain a choice leaves that approval pending.

## Deliver a review with incomplete evidence

```text
/agent-team Check our grant proposal against the budget and interviews. Give me a one-page review. Keep the originals read-only.
```

Suppose a reviewer finds a discrepancy in two budget tabs while another
locates conflicting interview passages. The lead can trace both findings
to their sources and rank them by impact. A useful excerpt might be:

> **Funding.** The proposal says $48,000. The visible line items add to
> $43,000. An additional $5,000 appears in the summary, but the formula
> refers to an unavailable workbook. The requested total remains unverified.
>
> **Reach.** Replace “all five sites confirmed” with “four sites confirmed
> and one pending.” The fifth interview records a request for more time.

If a reviewer cannot read the workbook, the lead can try another permitted
reader or reassign that piece without holding up the interview review.
The lead should preserve the gap if the source remains unavailable.

## Specify only what matters

Optional additions to any task can express a priority or a firm boundary.

- “Keep the main conversation short. Link to detailed evidence.”
- “Finish as quickly as you can while preserving the release checks.”
- “Use no more than two workers at once.”
- “Have a reviewer who did not author the change verify it independently.”
- “Do not publish or contact anyone.”
