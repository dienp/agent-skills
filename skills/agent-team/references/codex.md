# Codex

## Before proposing

Use the model catalog and active-agent list when available. For example,
some hosts expose `functions.list_agent_models` and
`collaboration.list_agents`. Check the session's stated concurrency limit.
A list of running agents alone cannot establish the maximum. If a setting
counts only subagents, add the main chat once when reporting total capacity.

Use the current chat for coordination. Compare eligible models using the
session's cost information when exposed. Treat catalog descriptions such
as "affordable" as estimates. The examples below illustrate capabilities.
They impose no minimum tier for any role.

| Assignment | Example model |
| --- | --- |
| Bounded implementation, extraction, fixtures | `gpt-6-luna` |
| Independent engineering, debugging, complex integration | `gpt-6.2-sol` |
| Visual inspection and computer use | `gpt-6.1-terra` |
| Architecture or synthesis requiring unusually complex judgment | `gpt-6.3-astra` |

Check whether a cheaper eligible model can handle the same deliverable.
Use a supported effort level sufficient for the task and respect any user
override. Do not assume faster models consume fewer credits.

Show exact IDs when known. If the host only supports inheritance, identify
that constraint in the proposal. A role label cannot switch the main model.

## After approval

Use the host's native subagent tool, such as `collaboration.spawn_agent`.
Prefer a fresh context for bounded assignments. For an explicit model or
effort override, set
`fork_turns="none"` and include all necessary context in the brief.
Use a distinct task name for each worker. Follow the tool's available
parameters and rules for model selection. If an approved model cannot
be selected, return to the approval step before substituting another.

Keep the parent responsible for dispatch. With eight available slots,
the parent can lead seven workers, or dispatch a separate lead and six
workers. Include the lead's own integration work in the schedule.
