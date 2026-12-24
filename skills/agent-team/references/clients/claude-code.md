# Claude Code

The Agent tool can delegate to subagents without configuring a separate
agent team. Check which definitions and tools the session permits. A
read-only explorer can locate a problem while a worker with edit access
can implement the repair.

For configured routing, omit the invocation's `model` argument. For an
explicit selection, the Agent tool accepts an available alias such as
`sonnet`. The agent definition has different syntax and can specify
`inherit` or a full model ID. Defaults and restrictions can affect the
result. Distinguish a requested alias from a confirmed runtime model.

Independent Agent calls can share a response. When work resumes, inspect
any partial changes before requesting further edits. A worker's context
and tool permissions can differ from the main conversation.

[Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
