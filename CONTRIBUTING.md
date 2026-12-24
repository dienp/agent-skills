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

Check that each installed copy contains `SKILL.md`, `agents/openai.yaml`,
the complete `references/capabilities/` and `references/clients/` directories,
and `references/lessons.md`. Open the links from the installed copy so
an accidental dependency on the repository is visible. For the Grok Build
Terminal UI, check the manual installation under `.grok/skills/agent-team/`.

## Reviewing Agent Team changes

Keep the entry point useful even when the lead reads no optional guide.
A capability guide should help with a decision. Leave the choice of
sequence, staffing and models to the lead within the user's constraints.
Client guides should reflect the tools available in that session. Link
to the relevant documentation for behavior that may vary across clients.

Keep the launcher, [README](README.md) and [examples](examples/agent-team/README.md)
consistent. Check the following distinctions when reviewing a change.

| Situation | What matters |
| --- | --- |
| The user describes only an outcome | The lead can organize work without requiring the user to choose staffing or a strategy. |
| The client or user restricts work to planning | The result is a plan. Implementation stays pending. |
| The user requires approval before delegation | No worker starts before that approval, including exploratory work. |
| The user requests a particular worker, model or independent review | The lead honors it or discloses the constraint that prevents it. |
| Capacity or routing is hidden | The lead distinguishes observed facts from estimates. A catalog entry alone cannot confirm the runtime model. |
| An input is missing or a worker stalls | Preserve partial results and keep the missing evidence visible. |
| An author changes a shared artifact after review | The lead can explain which evidence still applies to the delivered version. |

A useful change report distinguishes packaging checks from observed client
behavior. Record the client and relevant restrictions for any live checks.
Do not claim that link validation demonstrates runtime behavior. Keep private
prompts and data out of published records.

## Preserving evidence

Existing [benchmark records](benchmarks/agent-team/README.md) document
earlier versions. Their historical prompts, scoring scripts and results
belong together. Use the corresponding revision to interpret behavior
that has since changed. Keep any new experiments separate from previous
results and from ordinary package validation.

A [lesson](skills/agent-team/references/lessons.md) should identify the
observed condition, supporting evidence and the decision it might change.
Distinguish elapsed time from overlapping work, visible text from model
usage counters, and a measured result from an estimate. Preserve
counterexamples and limitations. A past result never authorizes new work.
