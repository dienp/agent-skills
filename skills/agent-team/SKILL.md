---
name: agent-team
description: "Propose a team using the cheapest capable model for each role and wait for user approval before starting. Use for coordinated research, writing, analysis, design, engineering or other parallel work in Codex, Claude Code, Cursor or Grok Build."
---

# Agent Team

Keep the approval conversation in the main chat. Apply the user's request
and any constraints from earlier turns. If the user already approved the
latest roster for this task, continue from [Execution](#execution).

## Proposal

Before approval, limit work to the read-only inspection needed to propose
the team. Do not delegate, modify files, run project checks or begin the
underlying task, even if the request says "build" or "implement".

1. Identify the goal, audience, constraints and independently useful
   deliverables. Derive roles from the task. A research brief may need
   source review and synthesis, a design critique may need accessibility
   and usability reviews, and a software change may need implementation
   and regression checks. Use only roles that contribute to the request.
   Read the guide for the running client, relative to this skill directory.
   Identify it by the session and its tools. A model name or shared
   installation path alone cannot identify the client.
   - [Codex](references/codex.md)
   - [Claude Code](references/claude-code.md)
   - [Cursor and Grok Build Agents Window](references/cursor.md)
   - [Grok Build Terminal UI](references/grok-build.md)
2. Check the available models, delegation tools and live capacity as far as
   the host allows. Distinguish verified limits from assumptions. If the
   host cannot delegate, say so and offer a planning-only or solo option.
3. Use the current chat as lead by default. If a separate lead is needed,
   include the main chat as dispatcher. Respect requested models and team
   size. Default to a ceiling of eight concurrent agents **including the
   main chat**. The user can change this ceiling. Count any existing active
   agents and respect lower runtime limits. Use fewer agents when tasks
   overlap. Schedule larger rosters in waves when necessary.
4. Apply [Model selection](#model-selection) to every assignable role.
   State the goal, proposed headcount and known capacity. Label unknown
   capacity as unverified. Show a **Proposed team** table with one row per
   agent, including the main chat. Use the columns **Agent**, **Model**,
   **Responsibility**, **Starts** and **Why this model**. Give each role
   a concrete output and dependency. Identify the model or routing policy.
   Summarize the key handoff in one sentence.

## Model selection

Default to the **cheapest capable model for each assignment**, including a
separate lead. Respect explicit user choices, budgets and quality or speed
requirements. Identify a fixed main chat or required model as such. Do not
start an extra agent just to change the lead model.

1. Define what success requires. Filter available options by tool access,
   input formats, context length and the judgment needed to meet the
   acceptance criteria. A model that cannot use a required tool is ineligible.
2. Compare the expected cost of completing the assignment among eligible
   options. Prefer the user's current plan rates, credits or usage multipliers
   when available. Consider input and output volume, extra calls and likely
   rework. A lower input rate alone may cost more for an output-heavy task.
3. If comparable costs are unavailable, use an explicitly identified
   economy tier or the lightest suitable model as a heuristic. Label the
   choice **estimated**. If routing is opaque or fixed, state **cost unknown**
   and show the routing policy. Never invent prices or claim verified savings.
4. Give a short reason in each row. When passing over a cheaper model, name
   the specific capability, constraint or observed failure that justifies it.
   A senior title alone does not require a premium model.

## Approval

For a proposal alone, deliver the roster and stop. For an execution request,
ask "Do you approve this team to start, or would you like to change any
models or responsibilities?" **End the turn and wait.** This also applies
to solo proposals.

- A later explicit approval of the latest roster, such as "go ahead" in
  response to the start question, authorizes execution. A later request
  to start the proposed team also counts. Silence, elapsed time and the
  initial task request do not count.
- If the user edits the roster, preserve unaffected assignments, show the
  complete revised table and wait for approval again. Answer questions
  without starting work. Stop if the user declines.
- Approval applies to the agreed task and assignments. Before changing
  membership, model or responsibility, explain the reason and obtain
  approval of the revised roster. Pause affected work until then.
  If a worker falls short, identify the failed criterion and propose the
  least expensive capable replacement. Never upgrade or downgrade silently.

## Execution

Use the host guide to dispatch only the approved agents. Agree on shared
definitions, output formats or interfaces. Assign one owner to each writable file, final
artifact or interactive session. If using a separate lead, have it return
worker briefs to the main chat for dispatch.

Give each worker a self-contained brief covering its assignment, relevant
user constraints, source locations, permitted actions, write scope if any,
expected result and completion criteria. Tell workers to report evidence
and blockers to the lead and leave further delegation to the main chat.

Launch independent workers together before waiting for results. Schedule
dependent tasks when inputs arrive. Reuse agents for follow-ups within
their approved assignments where supported. Respect the host's permissions
and the user's authorization throughout.

Review the actual outputs, resolve conflicts and verify the combined result
against the request. Match the check to the work, such as tracing claims to
sources, reconciling figures or exercising a user interaction.
Report the deliverable, each participating agent's
model and contribution, skipped assignments and any unverified gaps.
