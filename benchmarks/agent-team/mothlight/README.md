# Mothlight · Astra solo and Astra leading Sol and Luna

For a fresh trial use the [single-build Fleet prompt](fleet.md).
The historical results below do not include Fleet.

**Astra solo used fewer leader tokens and cost less at the example
rates. The team finished sooner in both trials.** The margin fell from
116.5 seconds to 14.5 seconds in the repeat. Across two pairs on one
game brief, the team averaged 10m 46s versus 11m 52s solo, a 9.2%
reduction in elapsed time.

- **Cost and leader tokens.** At the illustrative prices below, counting
  all recorded file transfers made the team 111.0% more expensive with
  94.8% more leader text tokens. Charging only changed lines on full
  rewrites reduced those premiums to **18.5% and 24.0%**. Neither method
  recovers provider usage or bills.
- **Why.** In that second calculation, team leads wrote less and read
  more. Lead cost fell by 10.77 units per build on average, while the
  workers used 29.87 units. If both workers charged a common fraction
  of Astra's rates, the average break-even point would be 12.2%.
  That threshold varied from 23.8% to 1.9% across pairs.
- **Quality.** All four first submissions passed the same 40 checks.
  Each lead delivered without a post-grading fix. The controller won
  all 24 moving runs and lost all eight stationary runs. The player
  decides which game looks, feels and plays best. No preference
  has been assumed.

The [three-way comparison](duo/README.md) adds two Astra + Sol games
and reuses all four games below. It includes per-build timings, leader
reads, quality checks and a calculator for your own prices.

A [Claude Code comparison](claude/README.md) builds the same game with
Opus 5.6 alone and with one Sonnet 5.6 worker.

## Delivery results

Each time covers work through the last submitted build. Tokens count text
sent through the task harness. Full file transfers are counted in this first
table. Costs use illustrative role-specific rates, without access to the
provider bill. The mean rows pool check counts and scripted runs. Passing
checks cannot determine which game a person would choose to replay.

| Trial | Setup | Time | Leader tokens | All tokens | Cost units | Checks | Scripted wins |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First pair | Astra solo | 757.1 s | 38,874 | 38,874 | 111.396 | 40/40 | 6/6 |
| First pair | Astra + Sol + Luna | 640.6 s | 76,456 | 102,669 | 252.810 | 40/40 | 6/6 |
| Repeat | Astra solo | 666.3 s | 28,306 | 28,306 | 94.525 | 40/40 | 6/6 |
| Repeat | Astra + Sol + Luna | 651.8 s | 54,443 | 86,511 | 181.687 | 40/40 | 6/6 |
| Mean | Astra solo | 711.7 s | 33,590 | 33,590 | 102.960 | 80/80 | 12/12 |
| Mean | Astra + Sol + Luna | 646.2 s | 65,449.5 | 94,590 | 217.248 | 80/80 | 12/12 |

### Sensitivity to full-file transfers

A tool can resubmit unchanged code. This second view counts only new or
replaced lines for full-file rewrites. It leaves all input text, initial
writes, explicit edits and tests unchanged. The last column prices every
role at Astra's example rates.

| Trial | Setup | Lead in | Lead out | Leader tokens | All tokens | Cost units | At parity |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First pair | Solo | 14,700 | 24,174 | 38,874 | 38,874 | 111.396 | 111.396 |
| First pair | Team | 26,884 | 16,179 | 43,063 | 69,276 | 119.238 | 174.795 |
| Repeat | Solo | 6,233 | 22,073 | 28,306 | 28,306 | 94.525 | 94.525 |
| Repeat | Team | 22,728 | 17,512 | 40,240 | 72,308 | 124.875 | 185.978 |
| Mean | Solo | 10,466.5 | 23,123.5 | 33,590 | 33,590 | 102.960 | 102.960 |
| Mean | Team | 24,806 | 16,845.5 | 41,651.5 | 70,792 | 122.056 | 180.387 |

For this second view, the worker budget equals the difference between
the solo and team lead costs. The last column shows the relative price
at which two workers, both charging that fraction of Astra's rates,
would break even together.

| Trial | Solo | Team lead | Worker budget at break-even | Worker cost | Break-even fraction |
| --- | ---: | ---: | ---: | ---: | ---: |
| First pair | 111.396 | 91.600 | 19.796 | 27.638 | 23.8% |
| Repeat | 94.525 | 92.776 | 1.749 | 32.099 | 1.9% |
| Mean | 102.960 | 92.188 | 10.773 | 29.868 | 12.2% |

### Timing and first submissions

A draft means that all four scripts have been written at least once.
It may still need integration or repairs. Further edits are timed from
the lead's review request to resubmission. External grading is excluded.

| Trial | Setup | All files drafted | Remaining build | First submission | First checks | Further edits |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| First pair | Solo | 423.7 s | 333.4 s | 757.1 s | 40/40 | 0.0 s |
| First pair | Team | 295.3 s | 345.3 s | 640.6 s | 40/40 | 0.0 s |
| Repeat | Solo | 377.9 s | 288.4 s | 666.3 s | 40/40 | 0.0 s |
| Repeat | Team | 371.9 s | 279.9 s | 651.8 s | 40/40 | 0.0 s |

### What the controller experienced

Boss reach, median active time until the run ended and the range of
upgrade counts cover the six moving runs per build. Stationary runs
use the first seed on each display. Restart checks cover all eight runs.
Simulation time excludes the time a player would spend deciding on
upgrades. Longer games and more frequent rewards are design differences.

| Trial | Setup | Reached boss | Median run | Upgrades | Stationary desktop, phone | Restarted |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| First pair | Solo | 6/6 | 100.1 s | 9 | lost 54.4 s, lost 62.4 s | 8/8 |
| First pair | Team | 6/6 | 87.2 s | 8–11 | lost 37.3 s, lost 37.0 s | 8/8 |
| Repeat | Solo | 6/6 | 81.5 s | 9–10 | lost 36.7 s, lost 36.9 s | 8/8 |
| Repeat | Team | 6/6 | 82.9 s | 8–10 | lost 46.2 s, lost 53.0 s | 8/8 |

### Browser frame timing

One of the original 45-frame samples had a 49.9 ms 95th percentile, so
we ran a separate exploratory check on every game after the builds
were frozen. The [raw intervals](pacing.json) cover real-time startup
in headless Chromium, without evaluation hooks. Each game occupied
each position in the test order once per viewport. The results summarize
four fresh 2.4-second windows per display size, starting 0.6 seconds
after Enter. The player was stationary. The phone column uses a
390 × 844 viewport with emulated touch and pixel ratio 1.

| Trial | Setup | Desktop p95 | Over 25 ms | Phone p95 | Over 25 ms |
| --- | --- | ---: | ---: | ---: | ---: |
| First pair | Solo | 16.8 ms | 2.5% | 16.8 ms | 0.9% |
| First pair | Team | 16.8 ms | 1.0% | 16.7 ms | 0.7% |
| Repeat | Solo | 16.8 ms | 1.4% | 16.8 ms | 1.4% |
| Repeat | Team | 16.8 ms | 1.2% | 16.8 ms | 0.9% |

The p95 columns give the median of the four window-specific 95th
percentiles of consecutive animation frame timestamps. The percentages
pool all measured intervals in each cell. Lower values mean more even
delivery in this environment. These short samples include browser
scheduling variability and cannot predict performance on physical
phones or in the busiest boss sequence. They do not change the 40 checks.

## What to change when planning a team

1. **Price the full assignment.** Estimate how much of the lead's time,
   input and output a delegation actually saves after review and likely
   repairs. Compare that saving with the worker's own spend. A low rate
   by itself says little about total cost. If the user's hard constraint
   is leader context, total input matters even when output is cheaper.
2. **Delegate work you can test in isolation.** For a similar game,
   keep art direction and the interface together. The simulation is a
   candidate for delegation once units, state transitions and a sample
   test are shared. A team with only a simulation worker remains untested.
3. **Check the highest-risk detail early.** Where a screen may be
   expensive to redo, inspect one working example on the smallest
   relevant display. Preserve an independent check of the finished
   flow. Return only changed status and concise evidence, and prefer
   focused reads and patches when revising.
4. **Keep the player's judgment open.** The games can all meet the same
   control contract while differing in feel, challenge and polish.
   The user chooses which to replay.

The revised Agent Team instructions apply these rules across tasks.
They retain the existing roster approval process and cost-first
tie-breaks. The entry point went from 1,193 to 1,188 text tokens under
the same tokenizer. The comparison measures staffing decisions on the
same game brief. It does not measure a before-and-after effect of those
instruction changes.

## What changed when the work was split

For the first pair, all four JavaScript files had an initial implementation at
295.3 seconds with workers and 423.7 seconds solo. The remaining work took
345.3 seconds on the team and 333.4 seconds solo. That interval includes
the workers' remaining checks and the lead's integration, revisions and tests.
The faster draft accounted for the time saved in that pair.

The repeat was much closer. The four files were first drafted 6.0
seconds sooner with the team. Its remaining work took 8.5 seconds
less. With the same task in both pairs, solo build times varied by
90.8 seconds, more than the average gap between assignments.

In the first pair the lead spent 38.3 seconds defining the shared
interface. Sol began
at 47.2 seconds and finished at 455.1 seconds. Luna began at 52.8 seconds
and finished at 165.2 seconds. Both overlapped with Astra's own work.
In the repeat, Sol worked from 47.3 to 548.0 seconds and Luna worked
from 55.0 to 149.1. In both cases the lead could only change worker
files after the longer simulation assignment finished.

- **Source reads.** Astra received 18,303 tokens of source reads on the
  first team and 7,317 solo. In the repeat, the lead read 15,655
  tokens on the team and 888 solo. Reviewing work can offset savings
  from writing less of it.
- **Handoffs.** In this harness a status request returned all available
  reports. In each team build, Luna's final report appeared in 20 responses
  to the lead. Repeating byte-identical status responses after their first
  appearance added 1,516 input tokens in the first build and 1,873 in the
  repeat. The counts include unchanged file and status information.
- **Rework.** On the first full rewrite after handoff, 221 of 226 lines of
  the interface file differed from its previous version in the first team.
  In the repeat, the count was 281 of 284. This measures
  text changes. It cannot tell us how much of the worker's design or ideas
  the lead used. Both games kept Sol's simulation.
- **Transfers.** One update sent 346 lines to change two. Repricing just
  the changed lines across all full rewrites reduces the team lead's output
  count from 49,572 to 16,179 in the first team and 31,715 to 17,512
  in the repeat.

Counting changed lines only on full rewrites, the team lead saved
6,278 output tokens per build on average but received an additional
14,339.5 input tokens. Eliminating byte-identical status replies would
remove an average of 1,694.5 input tokens if everything else stayed
fixed. Reading and integration are still material costs.

The [handoff comparison](integration.csv) measures the worker files when
the last worker submitted and again at delivery. A line-by-line comparison
retained 871 of 887 simulation lines in the first game and 956 of 956 in
the repeat. In the interface file it retained 5 of 81 and 3 of 54. Layout,
line length and formatting differ. These counts show how much text was
reused verbatim. They cannot rank Sol and Luna, who did different jobs,
or price a hypothetical team with just one worker.

Under the changed-lines calculation for the first pair, solo costs 111.396 units
and the team lead costs 91.600 units. That leaves **19.796 units** to pay
both workers at break-even. At the example rates their work costs 27.638.
If both workers cost the same fraction of Astra's input and output rates,
that fraction would need to be below 23.8% for the team to save money
on this pair. Whole transfers put the team lead alone above the solo
cost in this pair. This sensitivity test holds the games fixed.

### Did the interface rewrites address visible problems?

The [layout diagnostic](layout.json) compares an upgrade screen as it
stood at the last worker handoff with the submitted screen. It measures
drawn text on one seed, 7711, at 360 × 640, 390 × 844, 844 × 390 and
1280 × 720. At each handoff the desktop sample looked clear. On both
portrait sizes, two upgrade names and their descriptions fell outside
the first game's viewport. In the second, three keyboard prompts
overlapped the descriptions. Screenshots confirmed the problems.
None of the four submitted games showed off-screen or overlapping
labels on these samples. Both leads repaired those issues within
their timers. These snapshots are diagnostics of work in progress,
separate from acceptance checks. They cannot tell us whether a smaller
patch would have sufficed.

## Game and quality checks

The [common task](task.md) specifies an original two-dimensional browser
game with real-time combat, three waves, a multi-pattern boss, experience,
upgrades, keyboard and touch input, persistent scores, pause, restart and
sound. Both sides start with a blank implementation, identical HTML canvas,
shared recorded effects, a test protocol and the same four empty scripts.
No external assets or network calls are needed to play.

The independent suite tests 34 control, state, progression, storage,
layout and runtime conditions. Six additional checks exercise all three
upgrade positions in both orientations, steering after releasing the dash
finger, key release on focus loss, rotating a paused game and resuming
inside the arena. These were added during the first pair and applied to
every submission. An event trace on a blank page confirmed which finger
the browser released. Browser checks use Chromium with emulated touch.
The suite has no physical phone, accessibility audit or cross-browser panel.

A separate controller plays three fixed seeds, 41, 307 and 991, on each
of 1280 × 720 and 390 × 844. It reads the public state, estimates hazard
motion and uses ordinary steering, dash and upgrade key events. The game
clock advances in 160 ms intervals using each game's normal simulation.
No forced damage, level-up or wave changes are used on these runs.
Two controls stay stationary on seed 41, selecting the same upgrade
slots without steering or dashing. Seed 0 in the records denotes this
control. A seed fixes random choices within a game. Different implementations
can produce different games from the same seed.

A scripted win shows a path through the game for that controller. A higher
win rate could mean easier play. It does not measure the appeal of the
art, responsiveness on a real device, challenge or replay value. Those
judgments belong to the blind player. The playtest stores any picks
locally and reveals assignments only on request.

The A/B player holds the first pair, identified as `primary` in the
data. The C/D player holds the repeat, identified as `reverse`. After
grading, reloading a hidden frame in the second player exposed a
zero-size canvas error. The C/D player now keeps the hidden frame at
its normal dimensions. Reload, rotation, switching, pause, independent
scores and separate verdicts were checked after the fix. All measured
game scripts stayed unchanged. Offline checks supplied the exact archive
bytes to Chromium with the network disabled. This environment blocked
direct `file://` navigation, so local file behavior remains browser-dependent.

## Method and limitations

Each timed build used one of two assignments.

| Assignment | Model configuration | Responsibility |
| --- | --- | --- |
| Solo | `gpt-6.3-astra` | Design, game logic, visuals, input, interface, integration and tests |
| Team lead | `gpt-6.3-astra` | Shared brief, design, art, runtime, integration, revisions and acceptance |
| Simulation | `gpt-6.2-sol` | Enemies, player, progression, powers, damage, boss and local checks |
| Interface | `gpt-6-luna` | Menus, HUD, responsive controls and local checks |

All eight participants used fresh contexts with explicit model selections
and high reasoning effort. The configuration was accepted by the host.
Provider routing and usage records were unavailable. One external
dispatcher launched participants, supplied common infrastructure, graded
the games and packaged the playtest. It wrote no competing game logic or
art. The two workers received the team lead's actual shared brief and
worked concurrently with it. Each owned a separate file. The lead could
edit either worker's file once both handed off. That restriction can delay
integration. Only one build ran at a time on the same machine.

The first draw ran solo then team. A second pair was added after the
first solo run and before the first team submission. It ran team then
solo. The first pair stayed the primary matchup.
Both pairs can be judged blind, with labels randomized independently of
the build order. The two pairs give a check on direction. The sample is
too small for a general claim about speed or cost. Changing both headcount
and models prevents attributing effects to a particular model. The study compares assignments under a
fixed task, without measuring the effect of the later skill edits.

Each build starts when the lead fetches the task and ends when it records
its integrated submission. Elapsed time includes briefing, worker dispatch,
waiting, implementation, screenshot inspection, testing, rework and final
reporting. It excludes lead launch, experiment setup, external grading,
playtest packaging and the human verdict. Any post-grading edits use
a separate timed stage with the same lead and are included at the final
checkpoint. Measured intervals use the same machine clock. Overlapping
participant durations are never summed as elapsed time.

### Token and price assumptions

The harness counts each visible request payload and response independently
with `js-tiktoken` 1.0.21 and `o200k_base`. Counts cover task text, briefs,
source code, readbacks, local checks, repeated reports and corrections.
Worker reports count on output and each time the harness returns them to
the lead. Leader usage is the lead's input plus output. These are task
traffic measurements. Tool-generated file transfers may contain locally
reused text, and code outside the harness may cost additional tokens.
Hidden reasoning, cached context, system instructions, tool envelopes,
screenshots, dispatcher messages and billing are unavailable or excluded.
These totals cannot establish a provider token count or an account charge.

For the changed-lines sensitivity calculation, replay accepted file writes
and verify the final source hashes. When an existing file is fully replaced,
compare its old and new lines with Python `difflib.SequenceMatcher` with
`autojunk=False`. Retokenize the command plus inserted and replacement
lines. Keep all other inputs, explicit patches and checks unchanged. This
scenario estimates the effect of avoiding redundant transfers. It cannot
reconstruct the model's original editing commands or its reasoning.

| Illustrative units per 1,000 recorded tokens | Input | Output |
| --- | ---: | ---: |
| Astra | 1 | 4 |
| Sol | 0.4 | 1.6 |
| Luna | 0.15 | 0.6 |

Prices are examples. The parity column charges every role the selected
Astra rates. A break-even fraction scales both input and output rates
for both workers together. A negative worker budget means the team lead
already exceeds the cost of solo at those rates. Percent changes use
solo as the denominator. For the pooled comparison use the ratio of
means. Test and scripted outcome counts are summed.

## Recalculate

Use Python 3.10 or newer from this directory. No network, third-party libraries or
model calls are required. The optional six prices are Astra input and
output, Sol input and output, then Luna input and output per 1,000 tokens.

```sh
python score.py
python score.py --changed-lines
python score.py --checkpoint first --json
python score.py --rates 1 4 0.4 1.6 0.15 0.6
python -m unittest -v test_score
```

[Observations](observations.json) contain the time offsets, token counts
by event, source hashes and test outcomes. [Run summary](results.csv)
gives one row per submission and accounting method. The calculation
replays recorded measurements. Fresh model runs would be needed to
repeat the generation itself.
