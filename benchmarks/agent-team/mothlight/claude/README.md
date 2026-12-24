# Mothlight in Claude Code · Opus solo and Opus leading Sonnet

**The pair finished 25% sooner and cost 10% more.** Most of the extra
cost came from one expired prompt cache. Without it the two builds cost
about the same. This is one build per setup, so treat it as a
first reading in Claude Code and not as a general result.

- **Time.** Solo took 26m 39s and the pair took 19m 57s.
- **Cost.** Solo used $4.77 of tokens at list price and the pair $5.26.
  These come from the usage recorded on each API call, including
  cached context. The [earlier studies](../README.md) could only count
  visible text.
- **Quality.** Both games passed the same 42 contract checks. The
  scripted player beat the solo game in 4 of 6 moving runs and never
  beat the pair's. That gap is partly a limit of the test, explained
  below. Nobody has judged the games by playing them yet.

## Results

| Setup | Time | Cost | Output tokens | Contract checks | Run checks | Moving wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Opus 5.6 solo | 1,598.8 s | $4.77 | 129,112 | 42/42 | 6/6 | 4/6 |
| Opus 5.6 + Sonnet 5.6 | 1,197.5 s | $5.26 | 138,917 | 42/42 | 4/6 | 0/6 |

### Recorded usage

| Participant | Calls | Input | Cache read | Cache write | Output | Cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Solo | 19 | 44 | 3,799,394 | 286,442 | 129,112 | $4.77 |
| Pair lead | 19 | 40 | 3,617,556 | 336,120 | 103,681 | $4.48 |
| Pair worker | 10 | 20 | 1,206,796 | 122,249 | 35,236 | $0.78 |

Costs use list prices per million tokens at the time of the run.

| Model | Input | Five-minute cache write | Cache read | Output |
| --- | ---: | ---: | ---: | ---: |
| Opus 5.6 | $4 | $5 | $0.20 | $20 |
| Sonnet 5.6 | $2 | $2.50 | $0.10 | $10 |

## Why the pair cost more

The worker took over the simulation and the lead wrote 20% fewer output
tokens. That lowered the lead's cost by only $0.30, against $0.78 for
the worker.

The lead lost most of its saving in one step. It wrote 47,956 tokens in
a single call, and the next call started about six minutes after the
last cache write. The cache lasts five minutes. That next call wrote
92,622 tokens of existing context again, which added $0.44. The timing
fits an expired cache, though the usage record does not state a reason.
The solo builder and the worker never lost theirs.

| Accounting | Solo | Pair | Change | Lead saved | Worker cost |
| --- | ---: | ---: | ---: | ---: | ---: |
| As recorded | $4.77 | $5.26 | +10.1% | $0.30 | $0.78 |
| Without the lead's cache expiry | $4.77 | $4.81 | +0.8% | $0.74 | $0.78 |
| Same, all starting cold | $4.77 | $5.01 | +5.0% | $0.61 | $0.85 |
| Same, without startup context | $4.03 | $3.97 | −1.5% | $0.61 | $0.55 |

Only the first row happened. The others are estimates from the same
calls. The third charges every first prompt as a full cache write,
because the lead and worker found 27,810 tokens already cached and the
solo builder found none. The fourth removes the startup context of
about 87,000 tokens that each participant carried from the host's tools
and instructions. A lighter setup would sit closer to that row.

## How the work was split

| Step in the pair build | From the lead's start |
| --- | ---: |
| Brief for the worker written | 108.5 s |
| Worker started | 115.8 s |
| Handoff note written | 434.5 s |
| Worker finished | 439.2 s |
| Game submitted | 1,197.5 s |

The worker built the simulation while the lead worked on the art. The
final file kept 898 of the worker's 909 lines. The lead kept the
visuals, interface, input and integration. Neither build needed changes
after grading.

## What the checks showed

The contract checks cover controls, touch, pause, upgrades, storage,
layout and errors. The first pass reported 41 of 42 for solo and 40 of
42 for the pair. All three failures were mistakes in the test script,
which read touch-release events wrongly and tried too few tap positions.
The corrected script ran on both frozen games. No game file changed.

Six more checks use a scripted player on seeds 41, 307 and 991 at
1280 × 720 and 390 × 844, plus one stationary run at each size.

| Setup | Reached boss | Moving wins | Median moving run | Stationary runs | Restarted |
| --- | ---: | ---: | ---: | --- | ---: |
| Solo | 6/6 | 4/6 | 110.4 s | lost 22.1 s, lost 22.7 s | 8/8 |
| Pair | 6/6 | 0/6 | 103.5 s | lost 33.8 s, lost 34.9 s | 8/8 |
| Pair, boss visible to the player script | 6/6 | 1/6 | 123.8 s | lost 33.8 s, lost 34.9 s | 8/8 |

The pair failed two of these six checks, for a win and for the sound a
win plays. Its test state leaves the boss out of the enemy list. The
[brief](../task.md) does not say whether the boss belongs there, and the
player script relies on that list to aim and dodge. On a copy that adds
only the boss to the list, the script won once and all six passed. The
pair's game still looks harder for this script. That does not say which
game is better.

| Setup | Desktop p95 | Phone-size p95 | Frames over 25 ms |
| --- | ---: | ---: | ---: |
| Solo | 16.7–17.4 ms | 9.1–9.2 ms | 0% |
| Pair | 9.1–9.2 ms | 8.9–9.2 ms | up to 0.4% in one sample |

Frame times come from four short samples per size in headless Chromium.

## Method and limits

- Both builders got the same [brief](../task.md), blank files and test
  tool in fresh contexts. A coin flip put solo first. Only one build ran
  at a time.
- The solo builder and the lead ran Opus 5.6 at high effort. The worker
  ran Sonnet 5.6 at medium effort.
- The lead followed the Agent Team skill at commit `682802e`. The roster
  was fixed in advance, so the approval step was not tested.
  Skill changes made after that commit were not tested either.
- The session running the benchmark started the worker as soon as the
  lead's brief appeared. In this host a lead that starts a worker itself
  has to wait for it, which would have removed the overlap.
- Time runs from a builder's first record to its submission. Grading is
  excluded. Usage includes the short closing message after submission.
- The sound file is a replacement with the same interface. Times and
  scores should not be compared directly with the Codex studies, which
  used other models, accounting and checks.
- Not covered are human play, a physical phone, listening to the sound,
  a repeat, and a run in reverse order.

## Recalculate

Use Python 3.10 or newer from this directory. Prices are input, cache
write, cache read and output in USD per million tokens.

```sh
python compare.py
python compare.py --opus 4 5 0.2 20 --sonnet 2 2.5 0.1 10
python -m unittest -v test_compare
```

[Observations](observations.json) hold the usage of every call, timings,
checks, runs and file hashes.
