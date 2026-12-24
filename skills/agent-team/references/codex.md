# Codex

Check session rules before the catalog. When overrides require an explicit
model request, a cost or speed preference alone leaves workers on the configured
default or inherited route. If selectable, check IDs and effort with
`functions.list_agent_models` when available. “Affordable” is an estimate.

Use `collaboration.list_agents` for occupancy. Check limits separately.
A session cap may include the parent. Local Codex's
`agents.max_concurrent_threads_per_session` counts open spawned threads only.
In Fleet, reuse an available thread when appropriate. Completion alone
does not prove the host released its slot.

After approval, use distinct task names. With `collaboration.spawn_agent`,
omit model and effort for inheritance. Prefer `fork_turns="none"` with a
self-contained brief to avoid copying history. This mode is required for
model or effort overrides. Follow the live schema. Resume the same worker
for corrections when supported.

[Codex subagents](https://developers.openai.com/codex/subagents/)
