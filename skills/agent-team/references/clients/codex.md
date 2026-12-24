# Codex

Use the tools exposed in this session. A model catalog describes what
exists. Session and project rules determine what can be delegated or
overridden. Where a model override requires an explicit user request,
a speed or cost preference alone leaves the configured route in effect.

- **Availability.** When present, `collaboration.list_agents` shows
  occupancy and `functions.list_agent_models` lists selectable routes.
  Check the actual concurrency limit separately. The host may count the
  parent or keep completed threads open.
- **Context.** With `collaboration.spawn_agent`, a distinct task name
  helps route follow-ups. Where the schema supports it, `fork_turns="none"`
  with a self-contained brief avoids copying history. Verify the isolation
  required for a blind assignment, especially in a shared workspace.
- **Routing.** Omit model and effort to inherit the configured defaults.
  Consult the live schema for any restrictions on overrides or forking.
  A follow-up to the existing worker can preserve the context of a repair.

[Codex subagents](https://developers.openai.com/codex/subagents/)
