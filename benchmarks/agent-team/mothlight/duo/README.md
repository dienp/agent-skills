# Mothlight with one, two and three agents

**Astra solo was cheapest at the example prices and used the fewest
leader tokens. Astra with Sol and Luna finished first.** Astra + Sol sat
between them in both trials for time and leader usage. How much it saved over
three agents depended heavily on how we counted rewrites.

- **Against solo**, adding Sol saved 44.7 seconds per game on average
  and added 4,950 leader text tokens and 16.11 illustrative cost units.
  The time saved fell from 78.0 seconds in the first comparison to 11.5
  in the second.
- **Against three agents**, the duo took an extra 20.8 seconds on
  average. It saved 45.2% of estimated cost and 41.1% of leader tokens
  when counting full transfers. Excluding unchanged lines in full-file
  rewrites narrowed those savings to 2.4% and 7.5%. In the first trial,
  the adjusted cost favored three agents.
- **Quality** remains open for blind play. The duo passed 78 of 80
  automated checks. Both misses came from testing the initial power
  selection. Both duo games offered eight powers across complete runs. All
  12 moving runs reached the boss and 11 won. Each comparison roster
  passed 80 checks and won all 12 moving runs.

For this game, start with solo if keeping cost and leader use down is
the priority. If a shorter turnaround justifies higher spend, compare
the extra cost of each worker with the time actually saved. The
three-agent lead finished only 3.0 seconds ahead of the duo in the
second trial. Two builds per roster cannot establish a reliable speed
advantage for another project.

The [handoff follow-up](../handoffs/README.md) compares these six games
with three new Astra + Sol builds. It tests whether earlier agreement,
worker-owned repairs and narrower review reduce the lead's total workload.

## Delivery and text traffic

Each row averages two complete builds. Checks and moving runs are pooled. The first view counts every transferred line. Costs use illustrative rates.

| Setup | Time | Leader tokens | All tokens | Cost units | Checks | Moving wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 11m 52s | 33,590 | 33,590 | 102.96 | 80/80 | 12/12 |
| Astra + Sol | 11m 07s | 38,540 | 55,493 | 119.07 | 78/80 | 11/12 |
| Astra + Sol + Luna | 10m 46s | 65,449.5 | 94,590 | 217.25 | 80/80 | 12/12 |

### Repricing only the changed lines of full replacements

This scenario removes unchanged lines from whole-file replacements, keeping recorded input, first writes, explicit patches, checks and timing fixed. Parity prices all work at Astra’s example rates.

| Setup | Leader in | Leader out | Leader tokens | All tokens | Cost units | Parity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 10,466.5 | 23,123.5 | 33,590 | 33,590 | 102.96 | 102.96 |
| Astra + Sol | 18,886.5 | 19,653.5 | 38,540 | 55,493 | 119.07 | 151.42 |
| Astra + Sol + Luna | 24,806 | 16,845.5 | 41,651.5 | 70,792 | 122.06 | 180.39 |

### Change when choosing Astra + Sol

Changes use the comparison roster as denominator and the ratio of means. A negative value means less time, spend or text.

| Rewrites | Compared with | Time | Cost | Leader tokens | All tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| Whole files | Astra solo | −6.3% | +15.6% | +14.7% | +65.2% |
| Whole files | Astra + Sol + Luna | +3.2% | −45.2% | −41.1% | −41.3% |
| Changed lines | Astra solo | −6.3% | +15.6% | +14.7% | +65.2% |
| Changed lines | Astra + Sol + Luna | +3.2% | −2.4% | −7.5% | −21.6% |

## Individual builds

Numbers 1 and 2 identify repeats within a roster. They do not imply concurrent or randomized blocks.

| Build | Setup | Delivery | Whole leader | Whole cost | Adjusted leader | Adjusted cost |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Astra solo | 757.1 s | 38,874 | 111.40 | 38,874 | 111.40 |
| 1 | Astra + Sol | 679.2 s | 40,854 | 122.27 | 40,854 | 122.27 |
| 1 | Astra + Sol + Luna | 640.6 s | 76,456 | 252.81 | 43,063 | 119.24 |
| 2 | Astra solo | 666.3 s | 28,306 | 94.53 | 28,306 | 94.53 |
| 2 | Astra + Sol | 654.8 s | 36,226 | 115.87 | 36,226 | 115.87 |
| 2 | Astra + Sol + Luna | 651.8 s | 54,443 | 181.69 | 40,240 | 124.87 |

A draft is the first time all four scripts have been written, before acceptance. Remaining time runs through delivery and includes any further changes. Review time counts only work after external grading.

| Build | Setup | Draft | Remaining | First delivery | Review time | First checks |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Astra solo | 423.7 s | 333.4 s | 757.1 s | 0.0 s | 40/40 |
| 1 | Astra + Sol | 362.1 s | 317.1 s | 679.2 s | 0.0 s | 39/40 |
| 1 | Astra + Sol + Luna | 295.3 s | 345.3 s | 640.6 s | 0.0 s | 40/40 |
| 2 | Astra solo | 377.9 s | 288.4 s | 666.3 s | 0.0 s | 40/40 |
| 2 | Astra + Sol | 244.1 s | 410.7 s | 654.8 s | 0.0 s | 39/40 |
| 2 | Astra + Sol + Luna | 371.9 s | 279.9 s | 651.8 s | 0.0 s | 40/40 |

## What reached the lead

| Setup | Reads | Simulation | Interface | Status input | Repeated status | Reports shown |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 4,102.5 | 2,565.5 | 1,326 | 16 | 0 | 0 |
| Astra + Sol | 12,270.5 | 10,645 | 0 | 536 | 36 | 1.5 |
| Astra + Sol + Luna | 16,979 | 11,068.5 | 4,564.5 | 2,843.5 | 1,694.5 | 22 |

Reads include the simulation and interface columns. Status input includes waiting responses. Repeated status counts identical responses after their first occurrence. Reports shown counts worker report appearances, including repetitions. Source reads can cover the lead’s own code.

### Lead work on delegated files

| Build | Setup | Worker | Lines retained | Read input | Edit output | Adjusted edits |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Astra + Sol | Sol | 930/944 (98.5%) | 11,550 | 657 | 657 |
| 2 | Astra + Sol | Sol | 654/658 (99.4%) | 9,740 | 498 | 498 |
| 1 | Astra + Sol + Luna | Sol | 871/887 (98.2%) | 12,442 | 778 | 778 |
| 1 | Astra + Sol + Luna | Luna | 5/81 (6.2%) | 4,639 | 17,834 | 4,791 |
| 2 | Astra + Sol + Luna | Sol | 956/956 (100.0%) | 9,695 | 0 | 0 |
| 2 | Astra + Sol + Luna | Luna | 3/54 (5.6%) | 4,490 | 10,888 | 5,841 |

The [duo](integration.csv) and [three-agent](../integration.csv) comparisons count matching lines from each handoff retained at delivery. Sol owned the simulation and Luna owned the interface. Read input counts text returned from that file over the entire build. Edit output counts lead commands for that file, including the code sent. The adjusted column omits unchanged lines in full rewrites. Checks and integration in other files are separate. Line retention cannot measure how much of a design survived.

## What Sol could cost at break-even

The budget for Sol is the cost of solo minus the cost of the two-person lead. The last column scales both of Astra’s rates by a common factor for Sol. A negative budget means that even a free worker would leave the duo more expensive. Both accounting methods give the same result for these two rosters.

| Build | Solo | Duo lead | Sol budget | Sol cost | Sol fraction |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 111.40 | 97.59 | 13.81 | 24.68 | 22.4% |
| 2 | 94.53 | 97.41 | -2.89 | 18.46 | No break-even |
| Mean | 102.96 | 97.50 | 5.46 | 21.57 | 10.1% |

## Functional outcomes

| Build | Setup | Checks | Wins | Boss reached | Median run | Stationary losses | Restarts |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Astra solo | 40/40 | 6/6 | 6/6 | 100.1 s | 2/2 | 8/8 |
| 1 | Astra + Sol | 39/40 | 5/6 | 6/6 | 102.2 s | 2/2 | 8/8 |
| 1 | Astra + Sol + Luna | 40/40 | 6/6 | 6/6 | 87.2 s | 2/2 | 8/8 |
| 2 | Astra solo | 40/40 | 6/6 | 6/6 | 81.5 s | 2/2 | 8/8 |
| 2 | Astra + Sol | 39/40 | 6/6 | 6/6 | 96.3 s | 2/2 | 8/8 |
| 2 | Astra + Sol + Luna | 40/40 | 6/6 | 6/6 | 82.9 s | 2/2 | 8/8 |

Wins, boss encounters and median active game time refer to moving runs. The stationary controller picks upgrades without moving or dashing. A higher win rate might mean an easier game or a better fit for the controller. A player decides which version feels best.

### Why the two duo checks failed

The original test looked for six distinct names at the **first**
upgrade menu across 12 seeds. The first duo game offered five possible
starter powers. The second opened with the same three for every player.
Both broadened the pool after the first choice. The [brief](../task.md)
calls for at least six powers across runs.

After the first miss we added a [supplementary check](powers.csv) on
the stored offers and actual selections for **every** game. The six
moving runs collectively offered and selected eight unique powers in
each duo game. The solo games had nine each and the three-agent games
had eight and eleven. We kept the original score, verified the broader
requirement directly and requested no changes to the games. All six
deliveries are their first submissions.

One controlled run lost during the boss encounter in the first duo
build, on desktop seed 307 at 110.21 seconds. The stationary controls
lost all 12 runs. Every restart check succeeded. The seeded layout
check found no clipped or overlapping labels on the sampled upgrade
menus in any of the six delivered builds. Coverage is limited to those
screens and the [recorded conditions](#protocol-and-scope).

## What changed with one worker

**Speed.** Sending the simulation to Sol and keeping the art, user
interface and integration with Astra produced the earliest initial
set of files on average. The second duo wrote all four scripts in
244.1 seconds, followed by 410.7 seconds of further work. The interface
at that point was still missing gameplay screens. The three-agent repeat
first had four scripts at 371.9 seconds but still delivered sooner.
File creation is a poor stand-in for a playable build.

The solo and duo time ranges overlap. The faster solo game took 666.3 seconds,
12.9 seconds less than the slower duo. Both three-agent submissions
finished sooner than either duo, but the closest gap was only 3.0
seconds. All solo builds cost less at the illustrated prices than
either duo regardless of the pairing.

Sol began 32.9 and 27.1 seconds into the duo builds. The worker
submitted at 493.8 and 372.9 seconds. Astra spent a further 185.4 and
281.9 seconds on the games. This interval includes the lead's own
implementation, checks and polish. It cannot be attributed entirely
to the handoff.

**Leader usage.** In the duo, Astra wrote 3,470 fewer tokens per build
than solo and received 8,420 more. Of that increase, 8,168 tokens came
from the difference in source reads. The lead read an average of 10,645
tokens from Sol's simulation and sent 577.5 tokens of edits to it. Even
though at least 98.5% of Sol's lines survived in each duo game, these
reads counted toward leader usage. Repeated status responses averaged
only 36 tokens. Eliminating them alone would leave almost all of the
4,950-token gap.

**Cost.** At the example rates, lower output saved the duo lead 13.88
units per game. Added input cost 8.42, leaving 5.46 for Sol to break
even against solo. Sol cost 21.57 units on average. At the observed
volumes, a proportional worker rate around 10.1% of Astra's would
break even versus the 40% used in this example. In the second build
the duo lead alone cost more than solo. Price discounts alone cannot
reduce the leader's token count.

**Why accounting matters.** Neither solo nor the duo resent full
files during revisions. Both three-agent builds did. Their leads also
read and rewrote the interface assigned to Luna. They retained 5 of 81
and 3 of 54 handoff lines verbatim. Complete rewrites can preserve
ideas while changing formatting or structure. The older games show
[layout issues at handoff](../layout.json) that were resolved before
submission. There was no trial with Sol and Luna assigned the same
job. These observations do not establish a difference in model ability.

## What changed in Agent Team

1. Start with the cheapest feasible assignment. Include the lead's time
   for testing the complete product and any required independent checks.
   Treat each added worker as a separate decision. Compare the proposed
   split with the best smaller team that can meet the same requirements.
   Check how uncertain prices and text volumes affect the decision.
2. Make separate estimates for lead input and output. Estimate the cost
   of reading source, resolving conflicts and integrating the result
   even if no worker code needs replacing. A lower worker price cannot
   by itself fix an overrun of the leader's token limit.
3. Before dispatch, define a check the lead can run at the boundary of
   each component. Request interface changes, test results and remaining
   risks. Start with those checks and inspect more source when safety,
   missing evidence or a failing flow calls for it.
4. If an indirect test fails, keep the original result and check the
   requirement directly before requesting repairs. Human judgments
   about the finished game stay separate.

These changes apply to the skill's proposal and verification steps. The
approval and dispatch rules are unchanged. The experiment compared
staffing assignments on one game. It did not run a controlled test of the
new wording or establish general model rankings.

## Frame timing during play

We ran a fresh [frame timing check](pacing.json) of all six frozen
games in Chromium without the QA interface. Each started in real time
and idled for 600 ms after Enter. We recorded animation frame timestamps
over the next 2.4 seconds. Each game appeared in all six positions once
per viewport, for 72 windows in total. Each p95 is the median of six
window-specific 95th percentiles. The percentages pool all intervals
greater than 25 ms for that game and viewport. The phone viewport uses
touch emulation at a device scale factor of one. This short opening
sample cannot predict performance on a physical phone or during a busy
boss fight. This check measures rendering separately from implementation
time. The [earlier four-game data](../pacing.json) remain available.

| Build | Setup | Desktop p95 | Over 25 ms | Phone p95 | Over 25 ms |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | Astra solo | 16.8 ms | 3.2% | 16.8 ms | 0.6% |
| 1 | Astra + Sol | 16.8 ms | 0.8% | 16.8 ms | 0.9% |
| 1 | Astra + Sol + Luna | 16.8 ms | 0.9% | 16.7 ms | 0.6% |
| 2 | Astra solo | 16.7 ms | 0.7% | 16.8 ms | 0.6% |
| 2 | Astra + Sol | 16.7 ms | 0.9% | 16.8 ms | 0.6% |
| 2 | Astra + Sol + Luna | 16.8 ms | 1.1% | 16.7 ms | 1.1% |

All six games had median window p95 values between 16.7 and 16.8 ms
on each viewport. The share of intervals exceeding 25 ms ranged from
0.6% to 3.2% by build and viewport. Pooling both sizes and both games per
roster, 28 of 3,423 intervals exceeded 25 ms for the duo, 43 of 3,405
for solo and 31 of 3,416 for three agents. Timing noise and the short
sample limit the interpretation of these small differences.

## Protocol and scope

We added two new builds to the [original comparison](../README.md).
The [task](../task.md), starter HTML, recorded effects, Sol role,
browser tests, controller, seeds and input policy matched the earlier
study byte for byte. The four earlier games match the source fingerprints recorded in
[commit 4e03c0a](https://github.com/dienp/agent-skills/commit/4e03c0abbc9905c265b6337e3201c4ef73c3a8e3).
The scorer verifies the fingerprint of the earlier observations and
uses the same underlying accounting code. No earlier game was replaced.

| Setup | Astra 6.3 | Sol 6.2 | Luna 6 |
| --- | --- | --- | --- |
| Solo | Whole game and tests | — | — |
| Duo | Brief, art, controls, interface, runtime and integration | Simulation and local checks | — |
| Three | Brief, art, runtime and integration | Simulation and local checks | Interface, controls and local checks |

Each participant began with a fresh context, the stated model and high
reasoning effort. The exact requested models were `gpt-6.3-astra`,
`gpt-6.2-sol` and `gpt-6-luna`. The host accepted the configurations.
Provider-side routing and billing data were unavailable. The external
dispatcher launched Sol after the lead wrote its brief and ran the
independent evaluation. It did not write game code. Each worker owned
one file. The lead could edit a worker's file after all workers had
submitted. The duo used the original collaboration protocol, with the
interface assigned to the lead and the Luna slot removed. Neither
participant was told the earlier results.

The original order was solo, three, three, solo. The two duos ran
consecutively afterward on the same workspace. One build ran at a time.
The original trial labels `primary` and `reverse` pair the first and
second game from each assignment for display. The original random draw and reversed order applied only to the
four earlier builds. Service load and variation
between fresh contexts can affect duration. With two builds per setup,
one task and different assignments, these results describe this sample.
They cannot isolate the value of a particular model or prove which
roster will win on a new project.

Time runs from the lead opening the task through integrated submission.
It includes drafting a brief, worker launch, waiting, implementation,
local checks, screenshots, integration and revisions. Parallel work
counts once. Setup, lead startup, independent grading, packaging, the
user's vote and this analysis are excluded. A separate timed review, if
needed, is added at delivery. Initial timings remain available with
`--checkpoint first`.

### Quality and playability

The same 34 browser checks cover state, controls, leveling, damage,
pause, touch, storage, responsive sizing and runtime behavior. Six
additional checks test all upgrade buttons in both orientations,
continued steering when the dash finger lifts, releasing held input on
blur, rotating during pause and resuming inside the arena. The
[layout diagnostic](layout.json) measures drawn text on a seeded upgrade
screen at 360 × 640, 390 × 844, 844 × 390 and 1280 × 720. It samples
one menu at each size.

A separate controller ran each game at 1280 × 720 and 390 × 844 on
seeds 41, 307 and 991. It used movement, dash and upgrade keys with
160 ms of normal simulation per turn. A stationary control on seed 41
selected upgrades without steering or dashing. The records mark that
control with seed 0. The controller never forced a wave, damage or
level. Different games can consume the same seed differently. The
scorecards leave art, feel, challenge and replay value to the player.
The later three-way rounds reuse the old games. Someone familiar with
them may recognize an earlier entry despite the shuffled labels.

The blind player embeds the five original scripts for each game without
modification. The player was tested in Chromium at 320, 390, 844 and
1366 pixels wide. Checks covered switching, focus, pause, restoring high
scores, independent verdicts and the optional reveal. The offline test
served the exact ZIP contents to Chromium with networking disabled.
This environment blocked direct navigation to local files. Browser
storage and sound behavior can vary when opening local HTML files.

### Pricing and leader usage

The harness uses js-tiktoken 1.0.21 with o200k_base, counting each task
request and response independently. Tokens include briefs, game code,
source reads, test text, status messages and worker reports. A report
counts once as worker output and each time it appears as lead input.
Leader usage means the working Astra instance's input plus output.
Counts exclude the dispatcher's own usage, screenshots, system messages,
hidden reasoning, cache behavior and model/tool wrappers. The dispatcher
launched the measured agents and ran the independent grading. The
Astra task lead did the integration. These are observed text transfers. Neither calculation establishes the number of tokens
the provider billed.

A tool can resend unchanged text. The second calculation uses the
original line comparison for full-file replacements. Python's
`difflib.SequenceMatcher` with `autojunk=False` identifies inserted and
replaced lines. The harness retokenizes just those lines and the command.
Inputs, first writes and explicit patches are unchanged. We replayed the
accepted edits and checked their final source hashes. The adjusted view
tests sensitivity to file transfer style without reconstructing original
model generation. The [worker handoff comparison](integration.csv) also
uses exact matching lines. It measures verbatim reuse and is sensitive
to formatting.

Example prices are in arbitrary units per 1,000 recorded tokens.

| Model | Input | Output |
| --- | ---: | ---: |
| Astra | 1 | 4 |
| Sol | 0.4 | 1.6 |
| Luna | 0.15 | 0.6 |

## Recalculate offline

Use Python 3.10+ from this directory with the parent study present.
The six optional prices are input and output for Astra, Sol and Luna
in order. The commands use saved data without calling models.

```sh
python compare.py
python compare.py --changed-lines
python compare.py --rates 1 4 1 4 1 4
python compare.py --checkpoint first --json
python -m unittest -v test_compare
```

The [per-build CSV](results.csv) includes both checkpoints and both
accounting methods. Repeated rows for an unchanged submission represent
different ways of measuring the same work. The [new observations](observations.json)
and [earlier observations](../observations.json) contain event counts,
relative timestamps, code hashes and check results.
