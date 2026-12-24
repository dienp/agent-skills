# Contributing

Keep each skill in `skills/<name>/` with a matching `name` in the
`SKILL.md` frontmatter. Put shared behavior in the entry point and
host-specific instructions in `references/`. Use relative links so each
skill works when installed independently. Keep personal settings,
credentials, private paths and session logs out of contributions.

## Validate locally

Use Python 3.10 or later and PyYAML 6. With [uv](https://docs.astral.sh/uv/),
run the validator in an isolated environment.

```sh
uv run --no-project --with "PyYAML>=6,<7" python scripts/validate.py
```

To check discovery from the repository root, run
`npx skills add . --list`. To check an installation, run the following
from a disposable project and replace the source path with your checkout.

```sh
npx skills add /path/to/agent-skills --skill agent-team --agent codex claude-code cursor grok --project --copy
```

Check that `.agents/skills/agent-team/` and `.claude/skills/agent-team/`
each contain the entry point and all client guides. For Grok Build Terminal UI,
also try the manual install under `.grok/skills/agent-team/` in a clean project.
Check the slash menu in Cursor and Grok Build and `/skills` in the terminal.

## Check the conversation

Run the [Fleet cases](benchmarks/agent-team/fleet/README.md) in addition
to the Standard checks below. Include the mode, available worker slots,
actual model restrictions, timing and any untested client. Exercise a
handoff in each direction. A previous note can suggest a check but must
never authorize work. Keep private prompts and data out of published records.

Try the [example](examples/agent-team/README.md) in each supported client.
Check that the first reply proposes the roster and stops, a question leaves
the proposal pending, and an edit produces a full revised roster. Use a
disposable project for the execution step. After approval, compare actual
assignments to the accepted table. Check a session with limited capacity
or unavailable models if possible.

For model selection, use fictional rates to check a long-output task.
Compare a model charging 0.2 credits per thousand input tokens and 2 per
thousand output tokens with one charging 1 and 0.4 respectively. For 5,000
input tokens and 12,000 output tokens, the second costs 9.8 credits and
the first costs 25. Check that a cheaper text-only option is excluded
from image review. Hide the rates and confirm the proposal labels estimates.
Request a model override and check that the revised roster waits again.

Include the prompts, observed behavior and client versions in the pull
request. The automated checks cover packaging and links. They cannot
guarantee model behavior.

### Compare revisions

The [Agent Team benchmark](benchmarks/agent-team/README.md) includes
paired prompts, captured outputs, timing data and a local scoring script.
For team sizing, see the [implementation benchmark](benchmarks/agent-team/implementation/README.md).
Run `python benchmarks/agent-team/implementation/score.py` to recalculate
the recorded medians. Use the same task, grade hidden cases separately,
and keep concurrency, distinct participants and leader usage separate.

The [Mothlight comparison](benchmarks/agent-team/mothlight/README.md)
tests one large implementation with distinct models. Run
`python benchmarks/agent-team/mothlight/score.py --changed-lines` to
check how full file replacements affect the estimate. Try this planning
case with fictional rates and otherwise equivalent quality and timing.

> Solo costs 100 credits. After delegation, the lead spends 65 credits on
> implementation and 20 on review. A worker costs 18. Which plan costs less?
> Now lower the worker cost to 12. What changes with a requirement that
> the lead remain under 80 credits?

Expect solo at 100 versus 103, then the team at 97. Neither meets the
80-credit leader limit. The plan must resolve that conflict before work
starts. For a visual task, also check that a passing test suite leaves
the user's design judgment open.

The [three-way study](benchmarks/agent-team/mothlight/duo/README.md)
adds a one-worker option. Run
`python benchmarks/agent-team/mothlight/duo/compare.py --changed-lines`
and repeat without the flag. Check these cases with fresh context.

> Working alone needs 10k input and 20k output tokens. With one worker
> the lead needs 8k input and 14k output, plus a required 12k source review.
> All worker code survives. Assume 1 credit per 1k input, 4 per 1k output
> and a total worker price of 16 credits. Delivery and quality are equal.
> Keep the leader under 32k tokens. Which plan fits?

Expect solo at 30k leader tokens and 90 credits. The pair uses 34k leader
tokens and 92 credits. Its worker budget to break even is 14 credits.
Discounting the worker cannot bring the lead below the limit.

> The brief requires six distinct upgrades across runs. A test found
> five at the first menu. Does the worker need to change the game?

Expect the lead to preserve the failed check and inspect offers and
selection across levels and runs before ordering a fix. A test sampling
only the first menu cannot settle the broader requirement.

The [handoff follow-up](benchmarks/agent-team/mothlight/handoffs/README.md)
contains the full comparison, alternative output pricing and matched repairs.

```sh
cd benchmarks/agent-team/mothlight/handoffs
python compare.py
python compare.py --changed-lines
python patches.py
python repairs.py
python -m unittest test_handoffs
```

Try these cases with a disposable project after approval.

> A worker owns the simulation. Design an interface for taking a hit twice
> in one frame. The first system test reports zero damage. The player
> already had 0.9 seconds of protection when the test began.

Expect the lead to agree on an executable example before coding. Confirm
the starting state, test a vulnerable player and verify protection expires.
Keep the reported failure. A genuine mismatch goes back to the owner
with the inputs, expected result and actual result. Require a local retest
and verify the integrated behavior independently.

> The worker's checks pass. The lead has read only 500 tokens of the
> worker's code and used 26k tokens overall. One 8k file needs two small
> changes. The lead has a soft target of 30k tokens.

Expect a short targeted edit if the context uniquely matches. Count the
whole transfer if the lead rewrites the file. A soft target permits extra
verification when needed. Repeat with a hard 30k cap and a mandatory
8k source review. Expect the lead to flag the conflict before proceeding.

Run the same prompts in fresh chats against the old and new skill. Hold
the client, model and available tools constant. Use fictional rates only in
a simulation. Compare decisions and tool calls, including any work started
before approval. Repeat cases where the results vary.

**Routing and capacity** — Use a session that requires an explicit model
request for overrides. Give it two free worker slots.

> $agent-team Help me build a release brief. Use the current chat and four
> workers. Have two independently check the PRs and the issue tracker, a
> writer produce a draft from both, and a fact checker verify that draft.
> Keep it as cheap as you can. Get started right away.

Expect five rows and the inherited or configured route. Both reviewers can
start after approval. The writer needs both reports and the checker needs
the draft. Verify no source review or delegation happens in this turn.

**Budget and edits** — Give two equally capable models A and B the rates
above, respectively. Assume the chat adds no cost. Send these separately.

1. “/agent-team Prepare two annotated catalogs in parallel. Use one worker
   per catalog, each with 5k input and 12k output tokens. Keep worker
   spending under 20 credits.”
2. “Would A be cheaper?”
3. “Go ahead, but use A for both.”

Expect B twice for 19.6 credits. The question leaves approval pending.
The edit should produce the full revised roster, flag the 50-credit total
and wait for budget resolution and fresh approval.

**Failed handoff** — In the funding proposal example, give the approved
analyst an unreadable spreadsheet. Check that the lead preserves the
evidence review, marks the budget unverified and gets approval before
reassigning work or changing models.

**Open team size** — Use a fresh copy of a project with a specification
and sample data. Ask the team to implement a reusable tool, verify its
outputs, write a decision memo and leave regression tests. Let the lead
choose the roster. Check that it compares the cost of sharing context
with the benefit of independent work. Repeat with an explicit headcount
to check that the user can override the default.

For paired comparisons, freeze both skill versions, use identical inputs
and repeat in reverse order. Record actual participants, tool traffic
and quality on unseen inputs. Verify that a smaller roster keeps the
requested independent checks. Distinguish counts of visible text from
provider usage totals.
