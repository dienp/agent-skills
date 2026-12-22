# Example · Two players, one harvest

This illustrative conversation shows how to revise a proposal before any
worker starts. Model names depend on the host and account.

**Codex**

```text
$agent-team Fix a bug where two players can harvest the same crop. Use three agents total.
```

**Claude Code, Cursor and Grok Build**

```text
/agent-team Fix a bug where two players can harvest the same crop. Use three agents total.
```

## Proposed team

Three agents including the lead. In this example, the session has room
for all three. The two model columns illustrate Codex and Claude Code.
In a real proposal, display only the current client's model column.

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

### How this works in Cursor and Grok Build

In Cursor or the Grok Build Agents Window, the two developers could both
use an available coding agent configured with `model: inherit`. In Grok
Build's Terminal UI, both could use `general-purpose` with the model
configured for that type. In each case, list the actual model when known
and disclose any uncertainty. A role that can only inspect files cannot
write the regression test.

If the two developers already share the same model, the wallet check
still changes the assignment. Show the revised roster and wait for approval.

## After approval

The server worker owns the harvest handler. The regression worker owns
the test fixture. The lead checks that the winning player receives the
reward once, the other player gets a clear result and both clients agree
on the plot state. If a requested model is unavailable, the lead brings
the proposed change back to you before reassigning work.
