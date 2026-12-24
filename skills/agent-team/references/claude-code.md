# Claude Code

## Before proposing

Use the session's Agent tool. This workflow needs no Agent Teams setup.
Check enabled subagents, tool access and any concurrency limit. If the
chat switches models between planning and execution, show both when known.

Check effective routing. A forced subagent model can override individual
choices. Otherwise check the invocation alias, agent definition, session
default and parent model in that order. Built-ins such as Explore can
have their own defaults. Check aliases against the session. Subscription
costs cannot be inferred from API prices alone.

## After approval

Group ready Agent calls in one response. In Fleet, check that the
effective route stays in the approved pool before any switch.
For an approved override, pass a supported alias such as `haiku` or
`sonnet` in `model`. Omit that
argument for configured routing. The argument accepts neither full IDs
nor `inherit`. Choose a write-capable role for edits. Check partial results
before resuming a worker. Distinguish the requested alias from a confirmed
runtime model.

[Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
