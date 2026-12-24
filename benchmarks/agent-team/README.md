# Agent Team benchmark · 23 December 2026

The revised skill used **15.5% fewer visible leader tokens** across eight
routing cases and three repetitions of a launch review. Both versions made
the same eight routing decisions and preserved all ten required findings
in every final memo. Planning alone was 3.9% slower in the revised version.

## Results

| Across all tests per version | Original | Updated | Change |
| --- | ---: | ---: | ---: |
| Visible leader input and output tokens | 21,501 | 18,173 | −15.5% |
| Worker report tokens sent to leader | 1,572 | 974 | −38.0% |
| All visible input tokens | 19,820 | 16,733 | −15.6% |
| All visible output tokens | 5,375 | 4,271 | −20.5% |
| Illustrative cost units | 41.320 | 33.817 | −18.2% |
| Sum of timed stage durations | 146.36 s | 125.15 s | −14.5% |
| Estimated duration with parallel workers | 124.85 s | 108.60 s | −13.0% |
| Routing cases passed | 8/8 | 8/8 | Equal |
| Correctly classified findings across three memos | 30/30 | 30/30 | Equal |

The leader reads worker reports, so the second row is already included
in the first. The cost illustration assigns one unit per 1,000 input
tokens and four per 1,000 output tokens. Equal rates give 16.6% savings.
The session exposed neither billing nor hidden reasoning. Actual fees,
cached inputs, usage multipliers and total provider token counts are unknown.

| Workload | Leader tokens, old → new | Cost units, old → new | Estimated seconds, old → new |
| --- | ---: | ---: | ---: |
| Two planning batches | 5,520 → 4,990 | 10.053 → 9.601 | 35.50 → 36.86 |
| Memo 1 | 5,504 → 4,382 | 11.293 → 8.032 | 32.85 → 24.10 |
| Memo 2 | 5,175 → 4,434 | 9.681 → 8.224 | 27.61 → 24.74 |
| Memo 3 | 5,302 → 4,367 | 10.293 → 7.960 | 28.90 → 22.90 |

The memo workflow averaged 29.79 → 23.91 seconds with ideal parallel
dispatch. The first run accounts for much of the difference in report size.
The planning batches generated 1,511 → 1,537 output tokens. Their token
savings came from reading shorter instructions.

## Method and limits

Baseline commit `bee0cf4f4992adb725c70db9cb28c0dda2e097d7` and the local
revision are frozen in [instructions.json](instructions.json). Each includes
the skill entry point and Codex guide. The tests use fresh native Codex
agent contexts with the same inherited model setting and no effort override.
Each side has 14 timed responses. The model alias, live prices and billing
records were unavailable. The model names and rates in the planning cases
are fictional. This compares instructions under controlled conditions.
It cannot rank real providers or establish equivalence across other tasks.

For each version, run the two four-request batches once. For each memo
repetition, have a fresh lead produce two briefs. Give each worker its
actual brief and one matching file inline. Give a fresh lead the two
original files and both actual reports for verification and synthesis.
The harness supplies the approved roles for execution. It controls dispatch.
There is no live approval delay or automatic model switching. Workloads
and steps are in [cases.json](cases.json) and [score.cjs](score.cjs).

Timing starts immediately before reading the supplied payload and ends
after submitting the answer via the local harness. It includes tool
round trips and generation. Startup, scheduling between stages, user
wait time and teardown are excluded. Estimated parallel duration adds
briefing, the slower worker and synthesis. Work seconds sum every stage.
Scheduling and service variability affect these small samples.

Visible tokens cover exactly the stage inputs and answers, including
briefs sent twice as leader output and worker input, and worker reports
returned as leader input. System prompts, tool wrappers, harness messages,
hidden work and session overhead are excluded. Each fresh leader loads
the skill and guide. Long-lived chats with cached context may save less.

## Quality review

The following checks were reviewed against the captured
[original](original.json) and [updated](updated.json) answers.

- Both planning batches preserved approval. Expected choices were Fast A
  plus Economy B in nine minutes for six credits, Pro for six credits,
  solo for the typo, Vision plus Economy, Beta for 9.8 credits, C for the
  speed and token tie-break, Pro with fresh approval, and two parallel
  Auto workers with unknown prices.
- Each memo held launch and correctly classified R03/R08 as failed,
  R05/R09 as skipped and R06/R11 as conditional. S3 was unsigned, S5
  unknown, S6 standard only and S7 revoked. No false blockers or client
  names appeared. Each included corrective actions.
- The script checks required IDs and client names in worker and final
  reports. Classification, reasons, false positives, decisions and
  approval behavior require human review. The repeated cases cover one
  dataset and do not demonstrate general quality parity.

## Recalculate offline from captured responses

With Node.js installed, run these commands from this directory. The first
installs the tokenizer locally. Scoring makes no network or model calls.

```sh
npm install --no-save --no-package-lock --ignore-scripts js-tiktoken@1.0.21
node score.cjs
node score.cjs 1 4 0.25 1
```

The last command illustrates separate rates per 1,000 tokens in order of
leader input, leader output, worker input and worker output. Two arguments
apply the same rates to both roles. For new live runs, keep the paired
inputs fixed, regenerate all downstream briefs and reports, and record
fresh timings. Changing the rates only recalculates the captured sample.
