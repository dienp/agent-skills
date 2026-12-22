# Example · Review a funding proposal

An editor has a draft proposal, a budget spreadsheet and interview notes.
The goal is a one-page review that flags discrepancies before submission.
This illustrative conversation uses three agents. Actual models and file
access depend on the client.

**Codex**

```text
$agent-team Review the proposal against the budget and interview notes. Flag unsupported claims. Use three agents and leave the originals untouched.
```

**Claude Code, Cursor and Grok Build**

```text
/agent-team Review the proposal against the budget and interview notes. Flag unsupported claims. Use three agents and leave the originals untouched.
```

## Proposed team

Three agents including the lead. In this example, there is capacity for
all three. A real proposal shows only the current client's model column.

| Agent | Codex | Claude Code | Responsibility | Starts |
| --- | --- | --- | --- | --- |
| Editor | gpt-6.3-astra | Opus | Reconcile findings and produce a one-page review | After approval |
| Budget analyst | gpt-6.2-sol | Sonnet | Check requested funding against line items and cite cells | After approval |
| Evidence reviewer | gpt-6-luna | Haiku | Match each claim to a passage in the interview notes | Alongside the analyst |

The editor needs both reports to distinguish numerical errors from
claims that lack evidence.

**Assistant:** Do you approve this team to start, or would you like to change any models or responsibilities?

**You:** Give the evidence reviewer the same model as the analyst. Also flag interviews that contradict the proposal.

## Revised team

| Agent | Codex | Claude Code | Responsibility | Starts |
| --- | --- | --- | --- | --- |
| Editor | gpt-6.3-astra | Opus | Reconcile findings and produce a one-page review | After approval |
| Budget analyst | gpt-6.2-sol | Sonnet | Check requested funding against line items and cite cells | After approval |
| Evidence reviewer | gpt-6.2-sol | Sonnet | Cite supporting passages and flag contradictory interview evidence | Alongside the analyst |

**Assistant:** Do you approve this revised team to start?

**You:** Go ahead.

## After approval

The reviewers work independently. The editor checks the cited cells and
passages, then ranks issues by their impact on the submission. If the
spreadsheet cannot be read, the team identifies the missing evidence
instead of assuming that the totals match. The original files stay untouched.

## Adapting this example to Cursor and Grok Build

In Cursor or the Grok Build Agents Window, both reviewers might inherit
the lead's model. In Grok Build's Terminal UI, an `explore` worker can
search plain text. Use a worker with an appropriate spreadsheet reader for
the budget. Require read-only handling of the originals in both briefs.

List the model or routing policy actually available for each worker.
Even when the reviewers already use the same model, the new responsibility
still requires an updated roster and approval.
