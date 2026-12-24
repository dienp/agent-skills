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

The [Agent Team benchmark](benchmarks/agent-team/README.md) includes
paired prompts, captured outputs, timing data and a local scoring script.
