# Agent Team implementation benchmark

Four team sizes implemented the same Python order-processing library from an
empty directory. A fifth assignment tested whether moving regression writing
to a second agent helped. All trials used the same inherited model setting.

**Solo was cheapest at the same rates for every role.** Three contributors had the lowest
median time, just 2% below solo, while using 14.7% fewer leader tokens.
The dedicated tester saved the most leader context and increased total cost.

## Main comparison

Each row summarizes four runs. Tokens are visible text only. Cost units
use the same illustrative rates for all roles, 1 per 1,000 input tokens
and 4 per 1,000 output tokens. Fractional token counts are medians.

| Contributors | Worker assignments | Median wall time | Range | Cost units | Leader tokens | Team tokens |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Lead owns everything | 74.8 s | 68.8–77.0 s | 12.87 | 4,436 | 4,436 |
| 2 | Billing | 75.8 s | 70.4–80.6 s | 13.71 | 4,246 | 5,051.5 |
| 3 | Billing and validation | 73.3 s | 70.2–76.9 s | 14.05 | 3,784 | 5,558 |
| 4 | Billing, validation and allocation | 85.1 s | 82.7–93.5 s | 14.93 | 3,577 | 5,996 |

The lead implemented unassigned modules, integrated the results and wrote
the regression suite. Each worker owned one file. All 16 teams passed every
public check and all 200 hidden checks on the first submission. Each team's
tests detected 9 of 10 planted defects. The three-person team beat solo in
two of four blocks. Their medians differed by 1.5 seconds, less than the
observed variation. This sample does not establish a reliable speedup.

With three contributors, the median longest module took 13.0 seconds and
median handoff time was 10.5 seconds. With four, those values were 13.1 and
20.8 seconds. The fourth contributor reduced leader work but did little to
shorten the longest module. The lead still had to integrate and test the result.

## Separate two-person experiment

In four additional runs, the second agent wrote tests from the public
contract while the lead implemented all three modules. The lead then wrote
the integration function and ran the complete suite. Before integration,
the test owner could check syntax only. These trials ran later, so this
comparison is exploratory.

| Assignment | Median wall time | Range | Cost units | Leader tokens | Team tokens | Defects caught |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Delegate billing | 75.8 s | 70.4–80.6 s | 13.71 | 4,246 | 5,051.5 | 36/40 |
| Delegate regression tests | 83.6 s | 80.8–103.1 s | 17.85 | 2,875.5 | 6,543 | 37/40 |

The separate tester cut leader usage by 35.2% relative to solo. With the
same model rates its cost was 38.7% higher. Test writing became the longest
branch. Its median was 64.2 seconds. The final integration stage fell to
7.3 seconds, but the team still took 11.8% longer than solo overall.

One suite caught all ten defects. The other 19 missed a narrow accounting
error that deducted leftover stock for a blocked order at the end of the
batch. None of those 19 suites supplied an input that exposed this defect.
A separate diagnostic found that 19 of 20 suites detected stock being
consumed incorrectly during allocation. This extra diagnostic is excluded
from the scores above. A one-defect difference is weak evidence for a
general quality advantage.

## How to use the results

- Choose solo for a small, tightly coupled task if independent review is
  optional and lower total spend matters most.
- Estimate what each extra worker can take off the longest sequence of
  work after dispatch and integration. Compare assignments at the same size.
- If conserving the lead's context matters more than total tokens, delegate
  substantial independent work. Give the verifier concrete failure cases
  and a stopping condition. Run the tests on the integrated result.
- Use actual plan rates where available and preserve required quality checks.
  These samples do not justify a fixed team size for other codebases.

## What the timings include

Time starts when the lead receives the task and ends at the final integrated public
check. It includes briefing, worker launches, public corrections and resuming the lead.
It excludes the initial lead launch, the later hidden grader and experiment administration.
This host allowed an outer dispatcher and three active participants.
For four contributors the lead paused between briefing and integration while three
module owners ran. Launches were staggered, so at most three contributors
were active simultaneously. The dispatcher relayed work without writing any implementation.

For each trial, handoff time is elapsed time less briefing, the longest module stage
and final integration. It includes launch delays that extended the schedule, gaps
between stages and dispatch overhead. Removing it describes ideal overlap of the
recorded stages. Those numbers do not predict the runtime on another host.

## Scope and quality

All participants inherited the same model setting with no explicit effort
override and started with fresh histories. The same lead resumed to integrate.
Model version, usage multipliers, cache discounts, hidden reasoning and billed
totals were unavailable.
Visible input and output use the o200k_base tokenizer from js-tiktoken 1.0.21.
They cover instructions shown by the harness, briefs, code, reports and public
feedback. They omit tool wrappers, system prompts and the outer experiment messages.
A report counts once as worker output and once as lead input. Leader usage includes
implementation, testing and integration as well as coordination.

Each fresh directory received the same Python 3.12 order-processing contract.
A separate grader ran 40 validation, 40 allocation, 40 billing and 80 integrated
cases. Each checked exact values and types, repeatability and preservation of inputs.
Each submission used the same cases. Repetition measures consistency on
this input set.

Teams also wrote regression tests. Each suite had to pass an independent reference
before earning credit for detecting any of ten deliberately defective versions of
the public API. This test does not establish maintainability, a production defect rate
or correctness on other tasks.

## Assignment and order

The main study used four blocks. The sequence of team sizes was 1–2–4–3,
2–3–1–4, 3–4–2–1 and 4–1–3–2. Each size appeared once in each position.
The four exploratory trials came afterward. Every run had new participants,
an empty working directory and identical public function signatures.
The 20 trials used 48 participant contexts, including 20 leads. Participants
were allowed one correction per stage on a public failure. None was needed.
The hidden grader ran only after submission.

These experiments test fixed assignments under the execution guidance from
[revision 764a741](https://github.com/dienp/agent-skills/commit/764a741d1ce27dcc469f2cdcc9483ad44ee147de).
They exclude approval, roster generation and negotiation. The subsequent
skill changes concern planning and verification. The measurements do not
estimate the causal effect of those text changes.

## Price assumptions

The illustrative rate is 1 unit per 1,000 input tokens and 4 per 1,000 output
tokens for both roles. Each cost is calculated per run before taking the
median. The same applies to phase times, so separate medians need not sum.
These units are a way to compare token mixes. Actual account charges were unavailable.

At half the lead rates for worker input and output, the three-person plan
would cost 11.99 units versus 12.87 solo. It breaks even with solo at about
71% of the lead rates. This sensitivity calculation holds tokens fixed.
Changing models could change quality, latency and retries.

## Skill checks after the benchmark

Five subsequent mock requests exercised the revised planning guidance.
The lead kept a coupled patch solo, paired implementation and testing to
meet a deadline, chose four when a leader budget required it, scheduled four
participants with two worker slots, and sought fresh approval after a model
change. These checks used fictional estimates and never launched the proposed
teams. They are separate from the timed implementation runs.

## Recalculate

Run from this directory with Python 3.10 or newer. No packages, network
or model calls are required to recalculate summaries from the observations.

```sh
python score.py
python score.py --rates 1 4 0.5 2
python score.py --json
```

Rates are per 1,000 tokens, in the order lead input, lead output, worker
input and worker output. [Observations](observations.json) include phase
offsets, usage by role and defect IDs. The [per-run CSV](results-all.csv)
summarizes the measurements. The [task](task.md) gives the complete contract.
The scoring script summarizes saved data. Reproducing the actual time
measurements requires fresh live agents.
