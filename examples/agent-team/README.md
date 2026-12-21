# Example · Two players, one harvest

This illustrative conversation shows how to revise a proposal before any
worker starts. Model names depend on the host and account.

**Codex**

```text
$agent-team Fix a bug where two players can harvest the same crop. Use three agents total.
```

**Claude Code**

```text
/agent-team Fix a bug where two players can harvest the same crop. Use three agents total.
```

## Proposed team

Three agents including the lead. In this example, the session has room
for all three. Each client uses its own model column.

| Agent | Codex | Claude Code | Responsibility | Starts |
| --- | --- | --- | --- | --- |
| Lead | gpt-6.3-astra | Opus | Specify the expected result and integrate the fix | After approval |
| Server | gpt-6.2-sol | Sonnet | Accept only the first valid harvest | After approval |
| Regression | gpt-6-luna | Haiku | Reproduce two harvest requests for a single plot | In parallel with Server |

The lead will run the regression against the fix and check both players' inventories.

**Assistant:** Do you approve this team to start, or would you like to change any models or responsibilities?

**You:** Give Regression the same model as Server and have it check the wallet balance too.

## Revised team

| Agent | Codex | Claude Code | Responsibility | Starts |
| --- | --- | --- | --- | --- |
| Lead | gpt-6.3-astra | Opus | Specify the expected result and integrate the fix | After approval |
| Server | gpt-6.2-sol | Sonnet | Accept only the first valid harvest | After approval |
| Regression | gpt-6.2-sol | Sonnet | Reproduce concurrent requests and check inventory and wallet totals | In parallel with Server |

**Assistant:** Do you approve this revised team to start?

**You:** Go ahead.

## After approval

The server worker owns the harvest handler. The regression worker owns
the test fixture. The lead checks that the winning player receives the
reward once, the other player gets a clear result and both clients agree
on the plot state. If a requested model is unavailable, the lead brings
the proposed change back to you before reassigning work.
