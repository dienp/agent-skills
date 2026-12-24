# Mothlight with a revised two-person handoff

**Astra solo used the fewest leader tokens and cost the least at the example rates. The three-person team delivered fastest.** The revised pair eliminated Astra’s direct reads of Sol’s code, cutting total leader input by 65.8% versus the original pair. Sending whole art and UI files again in one game erased most of that saving.

## Headline results

The primary comparison uses two builds per setup. Time, cost and text are means per delivered game. **Lead tokens** count the working Astra’s measured input plus output. **All tokens** include workers. Costs use [illustrative rates](#prices-and-limits) per thousand measured text tokens. Checks and wins by a scripted moving player are totals. The [individual builds](#individual-games) show how much results varied.

| Setup | Time | Cost units | Lead tokens | All tokens | Checks | Moving wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 11m 52s | 102.96 | 33,590 | 33,590 | 80/80 | 12/12 |
| Astra + Sol, original | 11m 07s | 119.07 | 38,540 | 55,493 | 78/80 | 11/12 |
| Astra + Sol + Luna | 10m 46s | 217.25 | 65,449.5 | 94,590 | 80/80 | 12/12 |
| Astra + Sol, revised | 13m 15s | 156.49 | 37,838.5 | 60,501.5 | 79/80 | 12/12 |

Compared with the original pair, the revised pair took **2m 08s longer** (+19.2%), used **1.8% fewer leader tokens** and cost **31.4% more**. It won all 12 moving runs. The original pair won 11. The revised pair cost 28.0% less than the three-person team and used 42.2% fewer leader tokens, but delivery took 23.0% longer.

The goal was to beat solo on time, use at most 30,231 leader tokens and maintain quality. The revised pair averaged 7,607.5 tokens over that target and took 1m 23s longer than solo. A [replay with smaller edits](#can-focused-edits-preserve-the-result) reproduced the exact same game files at an estimated 27,102 leader tokens and 113.54 units per game. This met the token target on paper. Solo still cost less and the replay cannot establish a speed benefit.

**Recommendation for this task.** Start solo when cost or total leader tokens matter most. On a team, return a repair to the original owner when the savings justify the wait. Estimate the next write as well as the next read. Keep integrated checks. The [one missed check](#functional-evidence-and-play) in the revised pair involved a player who was already protected. Blind play remains the test of art direction, balance and replay value.

[Design](#what-changed) · [Token costs](#what-consumed-the-budget) · [Individual games](#individual-games) · [Quality](#functional-evidence-and-play) · [Repairs](#same-defect-two-repair-paths) · [Skill changes](#what-changed-in-agent-team) · [Recalculate](#recalculate-locally)

## What changed

The [original pair comparison](../duo/README.md) showed substantial source review even when the original worker's code was almost entirely retained. The earlier workflow already called for checking shared behavior and returning fixes when promising. This trial made those practices explicit and enforced file ownership in the harness.

1. **Sol kept the simulation.** Only Sol could change it, including repairs. Astra could send a reproduction and request a revision. The same Sol resumed. Astra owned art, UI, controls, runtime and system testing.
2. **Astra reviewed by exception.** The lead could request numbered simulation lines for a concrete risk, failure or open question. Ordinary checks, screenshots, behavioral probes and reports stayed available.
3. **The lead could see the budget.** The running estimates used soft targets of 2,000 simulation source tokens and 30,000 total leader text tokens per build. Astra could exceed both targets for quality. The test of success against solo used 10% fewer leader tokens, faster delivery and comparable quality.
4. **Both sides agreed on an executable acceptance test.** Astra supplied it in the brief. Sol confirmed it before either role could save implementation code. Both ran it on the same simulation. Both had to pass on the delivered version.

This is a comparison of the bundle on one open-ended game task. It cannot separate four causal effects. The [separate repair exercise](#same-defect-two-repair-paths) compares who handles the same defect in each game. These runs exercised the instructions through a harness. They do not measure how often agents will follow the edited skill in other clients.

## Which builds count

Read the [original plan](plan.md), [agreement display amendment](amendment.md), [matched repair protocol](diagnostics.md) and [damage follow-up](supplement.md). The scorer tests check the hashes of the plan and amendment against the frozen records.

The six controls are the two original solo, two original pair and two three-person games at commit `682802ef5e17c484a353746c80b47ad212e97ed5`. The prior [four-game observations](../observations.json) and [original pair records](../duo/observations.json) stay unchanged. The scorer verifies both digests. The three new games ran sequentially in fresh contexts with Astra 6.3 and Sol 6.2 at high effort. The controls were built earlier. Model speed, individual design decisions and tool load can all vary.

In the third build Sol also sent five unrequested progress notes to the outside operator. The operator did not forward them to Astra. Following the same harness boundary as the controls, those notes do not enter the comparison. Charging their 708 text tokens as extra Sol output would add 1.13 units to that game, with no change to leader tokens. Elapsed time already includes them.

In build 1 Sol confirmed the test 49.8 seconds in. The initial status response omitted the signal. After a display fix Astra first saw confirmation at 129.7 seconds. Two waits were already in flight. The gap includes potential parallel work. The study charges the whole elapsed time and never sums overlapping waits. A third fresh build was added before seeing any game result. Builds 1 and 2 remain primary. Builds 2 and 3 show performance with the corrected status from the start. They overlap the primary sample.

| Revised pair | Time | Cost units | Lead tokens | All tokens | Checks | Moving wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Planned, 1 + 2 | 13m 15s | 156.49 | 37,838.5 | 60,501.5 | 79/80 | 12/12 |
| Corrected signal, 2 + 3 | 12m 32s | 155.64 | 37,923 | 59,370 | 79/80 | 12/12 |
| All three | 13m 16s | 143.24 | 34,582 | 57,686 | 119/120 | 18/18 |

### Differences from each earlier setup

Each percentage uses the earlier roster's mean as the denominator. Negative means fewer seconds, estimated cost units or tokens. The last three rows reprice changed lines of full-file replacements for all participants. They keep the original time and inputs.

| Revised sample | Compared with | Time | Cost | Lead tokens | All tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| Planned | Astra solo | +11.7% | +52.0% | +12.6% | +80.1% |
| Planned | Astra + Sol, original | +19.2% | +31.4% | −1.8% | +9.0% |
| Planned | Astra + Sol + Luna | +23.0% | −28.0% | −42.2% | −36.0% |
| Corrected signal | Astra solo | +5.7% | +51.2% | +12.9% | +76.7% |
| Corrected signal | Astra + Sol, original | +12.8% | +30.7% | −1.6% | +7.0% |
| Corrected signal | Astra + Sol + Luna | +16.4% | −28.4% | −42.1% | −37.2% |
| All three | Astra solo | +11.8% | +39.1% | +3.0% | +71.7% |
| All three | Astra + Sol, original | +19.3% | +20.3% | −10.3% | +4.0% |
| All three | Astra + Sol + Luna | +23.2% | −34.1% | −47.2% | −39.0% |
| Planned, changed lines | Astra solo | +11.7% | +7.6% | −21.3% | +46.1% |
| Planned, changed lines | Astra + Sol, original | +19.2% | −6.9% | −31.4% | −11.5% |
| Planned, changed lines | Astra + Sol + Luna | +23.0% | −9.2% | −36.6% | −30.7% |

## What consumed the budget

The following numbers split the planned means. Simulation reads count explicit source transfers to Astra, including reads of Astra's own code when solo. Simulation edits count output tokens in accepted writes by Astra to that file. The remaining input and output include work on the lead's own scripts, reports and verification.

| Setup | Lead input | Core reads | Other input | Lead output | Core edits | Other output | Worker text |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 10,466.5 | 2,565.5 | 7,901 | 23,123.5 | 5,634 | 17,489.5 | 0 |
| Astra + Sol, original | 18,886.5 | 10,645 | 8,241.5 | 19,653.5 | 577.5 | 19,076 | 16,953 |
| Astra + Sol + Luna | 24,806 | 11,068.5 | 13,737.5 | 40,643.5 | 389 | 40,254.5 | 29,140.5 |
| Astra + Sol, revised | 6,463.5 | 0 | 6,463.5 | 31,375 | 0 | 31,375 | 22,663 |

Astra went from 10,645 tokens of simulation reads per game to zero. In the original pair, 2,872.5 of those tokens arrived before the first integrated check. Waiting to inspect until after that check alone would have left most of the reads. In the revised pair, the lead never used the 2,000-token exception allowance in either planned run. Astra saved 12,423 input tokens per game but sent 11,721.5 more output tokens. Sol's own input and output together rose from 16,953 to 22,663. More worker text and more expensive leader output help explain why price and leader token savings diverged.

Builds 1 and 3 stayed below the 30,000-token soft target at 27,900 and 28,069. The meter itself cost an average of 152 input tokens per planned game. Build 2 displayed 30,220 tokens before the lead sent two more whole-file replacements. The next meter showed 47,635. An occasional total can identify an overrun too late to prevent one. Check the size of the next write before sending it.

### Can focused edits preserve the result?

| Setup | Patches used | Full lead | Changed lead | Replay lead | Full cost | Changed cost | Replay cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | None | 33,590 | 33,590 | 33,590 | 102.96 | 102.96 | 102.96 |
| Astra + Sol, original | None | 38,540 | 38,540 | 38,540 | 119.07 | 119.07 | 119.07 |
| Astra + Sol + Luna | 8/10 | 65,449.5 | 41,651.5 | 42,276 | 217.25 | 122.06 | 124.55 |
| Astra + Sol, revised | 4/4 | 37,838.5 | 26,423.5 | 27,102 | 156.49 | 110.83 | 113.54 |

This additional replay uses the two planned games per assignment. **Full** counts the whole transfer. **Changed** counts only new or modified lines in replacement commands. **Replay** includes real old text, new text, delimiters and enough context to match the previous file uniquely. We used the original command handlers on disposable files and required exact output bytes. For each full-file rewrite we kept the shorter of the replayed patch or the actual replacement. The [transfer counts](replacements.json) and [scorer](patches.py) cover every game.

Astra's four replacements in game 2 sent 29,868 output tokens. Four accepted patches sent 8,395. Those four changes would save 21,473 output tokens in game 2, even including the match text. Across the older three-agent games, eight patches were shorter and two extensive UI replacements were cheaper whole. Compared with the original pair, the revised pair would use 29.7% fewer leader tokens and cost 4.6% less with these edits. The replay assumes the exact edits are known. It omits any extra reading or retries needed to devise them. It changes neither the games nor the measured times.

### Running estimates and the shared tests

Times run from the start of each revised build. The brief's output includes its test. Assertions count successful assertions on the delivered simulation. Meter input is the extra token cost of the displayed running totals. The next reading includes the previous meter suffix. The totals below come from the final event log.

| Run | Sol opens | Agrees | Lead sees | Brief out | Test subset | Assertions | Meter in | Source in | Lead text |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 47.4 s | 49.8 s | 129.7 s | 1,046 | 428 | 18 | 228 | 0 | 27,900 |
| 2 | 41.3 s | 43.3 s | 53.4 s | 1,052 | 502 | 15 | 76 | 0 | 47,777 |
| 3 | 42.4 s | 44.9 s | 48.5 s | 955 | 398 | 13 | 190 | 0 | 28,069 |

### What Sol changed during implementation

| Run | First handoff | Returns | Round trip | Relay | Await | Lead actions | Sol fix text | Sol fix cost | Lines retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 391.5 s | 1 | 145.9 s | 5.9 s | 8.5 s | 11 | 10,518 | 7.73 | 783/796 |
| 2 | 353.8 s | 1 | 143.0 s | 30.1 s | 80.3 s | 7 | 3,908 | 3.68 | 732/744 |
| 3 | 419.6 s | 1 | 168.6 s | 6.8 s | 89.1 s | 9 | 8,189 | 7.06 | 751/759 |

Round trip runs from requesting a change to Sol submitting the revision. Relay runs from the request reaching the harness until Sol reopens the task. Await covers the union of explicit lead wait commands during the round trip. The lead could use other tools while a wait was in progress. These quantities overlap and are already included in delivery. Lead actions exclude waits, status polls, budget and request commands. Sol fix text and cost cover Sol's resumed work. Matching lines compare the initial handoff with delivery using ordered exact lines.

In build 1, a seeded route won with five hearts and a boss fight of about four seconds. The lead sent the seed, controls, observations and desired difficulty. With the revised simulation the same route won with one heart, going from 78.24 to 81.59 seconds. The peak enemy count in wave 3 went from two to six. The four simpler control routes still lost. Each lost earlier after tuning. The lead performed 11 other actions during the 145.9-second revision, and its final explicit wait overlapped 8.5 seconds.

In build 2, a stationary replay with the first choice whenever offered found no enemies at six of the first 24 samples. The same steps after tuning found enemies at every sample. The first choice moved from 1.55 to 2.58 seconds and the stationary loss from 39.92 to 28.95 seconds. The revision took 143.0 seconds, including about 30 seconds for relay. The opening became busier and less forgiving. Whether it feels better is a player judgment.

In build 3 the lead sampled seeds 47–50 at 850 ms intervals. On fresh replays the first wave peaked at one visible opponent before tuning and three to four afterward. The idle player on seed 47 reached the first choice at 4.21 seconds instead of 1.85 and lost two hearts in the first wave. No moving route in this sample took first-wave damage.

## Prices and limits

Each role uses its own illustrative prices. All figures are cost units. The final column prices the same team text at Astra's rates for everyone.

| Setup | Lead in | Lead out | Lead spend | Sol spend | Luna spend | Total | At Astra rates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 10,466.5 | 23,123.5 | 102.96 | 0.00 | 0.00 | 102.96 | 102.96 |
| Astra + Sol, original | 18,886.5 | 19,653.5 | 97.50 | 21.57 | 0.00 | 119.07 | 151.42 |
| Astra + Sol + Luna | 24,806 | 40,643.5 | 187.38 | 26.62 | 3.25 | 217.25 | 275.58 |
| Astra + Sol, revised | 6,463.5 | 31,375 | 131.96 | 24.53 | 0.00 | 156.49 | 193.28 |

The maximum Sol spend that lets the revised pair match solo equals solo spend less the remaining lead spend. The rate at parity scales both Astra rates by the same fraction for Sol, holding token volumes fixed. A negative budget means even a free Sol would leave solo cheaper.

| Revised sample | Solo | Pair lead | Sol budget | Sol spend | Sol rate at parity |
| --- | ---: | ---: | ---: | ---: | ---: |
| Planned, 1 + 2 | 102.96 | 131.96 | -29.00 | 24.53 | No break-even |
| Corrected signal, 2 + 3 | 102.96 | 131.30 | -28.34 | 24.34 | No break-even |
| All three | 102.96 | 117.93 | -14.97 | 25.31 | No break-even |

The default rates are 1 input and 4 output for Astra, 0.4 and 1.6 for Sol, and 0.15 and 0.6 for Luna. At these rates the planned lead alone cost 29.00 units more than solo. Counting just changed lines lowered the pair's cost to 110.83, still 7.6% above solo. Under that accounting Sol would need to cost at most 27.2% of Astra's rates for the pair to match solo. With the shorter accepted edits the corresponding ceiling is about 22.7%.

## Individual games

1 and 2 index independent runs within each historical roster. The new pair also has replication 3. The adjusted columns remove unchanged lines in full replacements. All other columns use full transferred text.

| Setup | Run | Time | Cost | Lead tokens | All tokens | Adjusted cost | Adjusted lead |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 1 | 757.1 s | 111.40 | 38,874 | 38,874 | 111.40 | 38,874 |
| Astra solo | 2 | 666.3 s | 94.53 | 28,306 | 28,306 | 94.53 | 28,306 |
| Astra + Sol, original | 1 | 679.2 s | 122.27 | 40,854 | 60,727 | 122.27 | 40,854 |
| Astra + Sol, original | 2 | 654.8 s | 115.87 | 36,226 | 50,259 | 115.87 | 36,226 |
| Astra + Sol + Luna | 1 | 640.6 s | 252.81 | 76,456 | 102,669 | 119.24 | 43,063 |
| Astra + Sol + Luna | 2 | 651.8 s | 181.69 | 54,443 | 86,511 | 124.87 | 40,240 |
| Astra + Sol, revised | 1 | 883.4 s | 118.44 | 27,900 | 54,318 | 118.44 | 27,900 |
| Astra + Sol, revised | 2 | 706.0 s | 194.55 | 47,777 | 66,685 | 103.23 | 24,947 |
| Astra + Sol, revised | 3 | 798.2 s | 116.74 | 28,069 | 52,055 | 116.74 | 28,069 |

A draft is the first point when all four scripts had been written at least once. It can be incomplete. Remaining time includes further coding, testing, repair, integration and any timed review after external grading.

| Setup | Run | All files present | Remaining | First delivery | Review | First checks | Final checks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 1 | 423.7 s | 333.4 s | 757.1 s | 0.0 s | 40/40 | 40/40 |
| Astra solo | 2 | 377.9 s | 288.4 s | 666.3 s | 0.0 s | 40/40 | 40/40 |
| Astra + Sol, original | 1 | 362.1 s | 317.1 s | 679.2 s | 0.0 s | 39/40 | 39/40 |
| Astra + Sol, original | 2 | 244.1 s | 410.7 s | 654.8 s | 0.0 s | 39/40 | 39/40 |
| Astra + Sol + Luna | 1 | 295.3 s | 345.3 s | 640.6 s | 0.0 s | 40/40 | 40/40 |
| Astra + Sol + Luna | 2 | 371.9 s | 279.9 s | 651.8 s | 0.0 s | 40/40 | 40/40 |
| Astra + Sol, revised | 1 | 528.3 s | 355.2 s | 883.4 s | 0.0 s | 40/40 | 40/40 |
| Astra + Sol, revised | 2 | 297.8 s | 408.2 s | 706.0 s | 0.0 s | 39/40 | 39/40 |
| Astra + Sol, revised | 3 | 422.4 s | 375.8 s | 798.2 s | 0.0 s | 40/40 | 40/40 |

Of the 127.7 additional seconds the revised pair took on average over the original pair, 110.0 came before the first draft and 17.7 afterward. With the corrected display throughout, builds 2 and 3 averaged 360.1 seconds to the draft and 392.0 seconds thereafter. Fix requests overlapped other work, so treating every second of a revision as a delay would overstate the time available to save.

The lead input, output and source columns count transfers. Sol reads count Sol's source read commands. Sol total includes both input and output. The three-agent roster also has Luna, whose contributions appear in the [previous handoff audit](../duo/README.md#lead-work-on-delegated-files).

| Setup | Run | Lead in | Lead out | Reads of core | Edits to core | Sol reads | Sol total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 1 | 14,700 | 24,174 | 4,246 | 5,488 | 0 | 0 |
| Astra solo | 2 | 6,233 | 22,073 | 885 | 5,780 | 0 | 0 |
| Astra + Sol, original | 1 | 21,943 | 18,911 | 11,550 | 657 | 0 | 19,873 |
| Astra + Sol, original | 2 | 15,830 | 20,396 | 9,740 | 498 | 0 | 14,033 |
| Astra + Sol + Luna | 1 | 26,884 | 49,572 | 12,442 | 778 | 0 | 18,062 |
| Astra + Sol + Luna | 2 | 22,728 | 31,715 | 9,695 | 0 | 0 | 24,885 |
| Astra + Sol, revised | 1 | 6,806 | 21,094 | 0 | 0 | 2,542 | 26,418 |
| Astra + Sol, revised | 2 | 6,121 | 41,656 | 0 | 0 | 0 | 18,908 |
| Astra + Sol, revised | 3 | 7,471 | 20,598 | 0 | 0 | 2,312 | 23,986 |

## Functional evidence and play

| Setup | Run | First offers | Full offers | Picked | Boss | Wins | Median run | Idle losses | Restarts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 1 | 9 | 9 | 9 | 6/6 | 6/6 | 100.1 s | 2/2 | 8/8 |
| Astra solo | 2 | 9 | 9 | 9 | 6/6 | 6/6 | 81.5 s | 2/2 | 8/8 |
| Astra + Sol, original | 1 | 5 | 8 | 8 | 6/6 | 5/6 | 102.2 s | 2/2 | 8/8 |
| Astra + Sol, original | 2 | 3 | 8 | 8 | 6/6 | 6/6 | 96.3 s | 2/2 | 8/8 |
| Astra + Sol + Luna | 1 | 8 | 8 | 8 | 6/6 | 6/6 | 87.2 s | 2/2 | 8/8 |
| Astra + Sol + Luna | 2 | 7 | 11 | 11 | 6/6 | 6/6 | 82.9 s | 2/2 | 8/8 |
| Astra + Sol, revised | 1 | 9 | 9 | 9 | 6/6 | 6/6 | 89.3 s | 2/2 | 8/8 |
| Astra + Sol, revised | 2 | 8 | 8 | 8 | 6/6 | 6/6 | 97.7 s | 2/2 | 8/8 |
| Astra + Sol, revised | 3 | 9 | 9 | 9 | 6/6 | 6/6 | 91.4 s | 2/2 | 8/8 |

Each game has 34 browser checks plus six touch, focus and rotation checks. Two viewport sizes each contribute three moving seeds (41, 307 and 991) and one stationary control (0). The controller uses ordinary movement, upgrades and dashes. It receives no artificial XP, health or boss shortcut. Median run time covers the six moving attempts. The [layout checks](layout.json) also cover the three new upgrade menus at widths of 360, 390, 844 and 1280 pixels. The [original task](../task.md) requires six distinct powers across runs. The first-menu check samples only initial offers across seeds. The [full-run counts](powers.csv) are separate evidence. All original failures stay in the score.

Both earlier pair games failed the first-menu proxy and each offered eight powers over full runs. The revised pair's second game missed the ordinary damage test. In seed 7241 at 1.93 seconds, an enemy had already taken a heart and 0.943 seconds of immunity remained. The test required losing another heart immediately. The game correctly blocked it. That score remains 39/40.

After observing this, we added a separate two-seed check to every game. It starts from a vulnerable state, hits again immediately and after 150 ms, waits for protection to expire, then hits once more. All 18 follow-up cases lost one heart on the first and final hits and none in between.

### Fault detection

Each lead's simulation test ran against its delivered build and five isolated, deliberately broken copies. The changes remove ordinary contact protection, remove dash cooldown, repeat an offered name, change the boss wave or disable the M key. The table shows which changes the **shared simulation test** caught.

| Run | Damage | Cooldown | Choices | Boss | Mute |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Caught | Caught | Caught | Caught | Missed |
| 2 | Caught | Caught | Caught | Caught | Missed |
| 3 | Caught | Caught | Caught | Caught | Missed |

All three intact games passed. The shared tests caught all 12 deliberately introduced simulation faults and missed all three broken mute keys. The independent browser probes confirmed that each edit broke precisely its intended check among the five probes. The shared tests only load the simulation, so they cannot catch a disconnected UI key. The faults deliberately target basic requirements. Their detection rate cannot predict coverage of unrelated defects.

### Same defect, two repair paths

| Run | Fixer | Repair | With acceptance | Lead text | All text | Cost | Checks | Exact |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Astra | 24.9 s | 24.9 s | 1,387 | 1,387 | 1.71 | 40/40 | 0/1 |
| 1 | Sol | 21.8 s | 26.9 s | 292 | 1,617 | 1.26 | 40/40 | 1/1 |
| 2 | Astra | 22.6 s | 22.6 s | 1,673 | 1,673 | 2.07 | 39/40 | 0/1 |
| 2 | Sol | 19.9 s | 24.5 s | 306 | 1,283 | 1.17 | 39/40 | 1/1 |
| 3 | Astra | 22.4 s | 22.4 s | 847 | 847 | 1.14 | 40/40 | 1/1 |
| 3 | Sol | 19.4 s | 24.2 s | 304 | 1,464 | 1.22 | 40/40 | 1/1 |
| Mean | Astra | 23.3 s | 23.3 s | 1,302.3 | 1,302.3 | 1.64 | 119/120 | 1/3 |
| Mean | Sol | 20.4 s | 25.2 s | 300.7 | 1,454.7 | 1.22 | 119/120 | 3/3 |

Rows marked Mean pool checks and exact restorations and average all other numbers. Both original participants independently received the same ticket on isolated copies of their game with ordinary post-hit protection disabled. Each had to reproduce the expected protection in a browser test, preserve dash and pass the shared test. Astra went first on games 1 and 3, Sol on game 2. They retained their own prior context. The repair time runs from opening the ticket through reporting a verified fix. Each copy faced all 40 external checks separately.

The Sol path charges the lead for receiving and forwarding the ticket, reading the report and running a fresh acceptance check. It includes the wall time of that check. Routing and acceptance used fixed scripts. Dispatch inference, operator delay and extra lead judgment are excluded here. The measured cost of routing is therefore a lower bound. Real repair requests in the full builds include elapsed relay time. No exercise costs or results enter the game benchmark.

**Returning this repair to Sol saved 76.9% of lead text and 25.6% of estimated cost on average.** Sol performed the repair 12.5% faster. With the extra acceptance check the delegated path took 25.24 seconds versus 23.27 seconds directly, 8.5% longer. Total team text rose 11.7%. The third delegated repair cost slightly more. All six copies passed the targeted damage, dash and contract checks. They retained the same original external scores, including the failed timing check in game 2.

Exact means byte-for-byte restoration of the original simulation. This is a follow-up measure of fidelity, separate from the original score. Sol restored all three. Astra set protection to 1.20 instead of 0.97 seconds in game 1. In game 2 Astra chose 0.90 seconds plus 0.25 per Silver Veil rank, versus 1.06 plus 0.34 originally. Both restored 0.91 seconds in game 3. The ticket described the expected behavior and omitted the original timing values. Sol had written the simulation, while Astra had never inspected it. This compares ownership and retained context along with models. Avoid generalizing it to difficult or unrelated fixes.

### Real-time frame sampling

The same Chromium environment replayed all nine final games in balanced order, with each occupying every position once per screen. Each window samples 2.4 seconds after 0.6 seconds of warm-up. The p95 column gives the median of nine within-window 95th percentiles, in milliseconds. Range gives their minimum and maximum. The share over 25 ms pools all frame intervals for that game and screen. The desktop viewport was 1280 × 720. The phone viewport was 390 × 844 in the same browser.

| Setup | Run | Desktop p95 | Range | Over 25 ms | Phone p95 | Range | Over 25 ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra solo | 1 | 16.8 | 16.7–33.4 | 3.5% | 16.7 | 16.7–16.8 | 0.8% |
| Astra solo | 2 | 16.8 | 16.7–16.8 | 1.6% | 16.8 | 16.7–33.4 | 1.8% |
| Astra + Sol, original | 1 | 16.8 | 16.7–16.8 | 1.6% | 16.8 | 16.7–16.8 | 1.0% |
| Astra + Sol, original | 2 | 16.7 | 16.7–16.8 | 0.7% | 16.8 | 16.7–16.8 | 1.1% |
| Astra + Sol + Luna | 1 | 16.8 | 16.7–16.8 | 1.6% | 16.8 | 16.7–16.8 | 1.2% |
| Astra + Sol + Luna | 2 | 16.8 | 16.7–16.8 | 1.3% | 16.8 | 16.7–16.8 | 1.1% |
| Astra + Sol, revised | 1 | 16.7 | 16.7–16.8 | 0.5% | 16.8 | 16.7–16.8 | 0.9% |
| Astra + Sol, revised | 2 | 16.8 | 16.7–33.3 | 1.6% | 16.8 | 16.7–16.8 | 1.1% |
| Astra + Sol, revised | 3 | 16.8 | 16.7–16.8 | 0.9% | 16.8 | 16.7–16.8 | 1.2% |

The earlier 45-frame spot check on revised game 2 had a desktop p95 of 83.3 ms. In this separate test, one of its nine desktop windows reached 33.3 ms and the rest stayed at or below 16.8 ms. Across all games, 159 of 162 windows had p95 at or below 16.8 ms. Of 22,861 intervals, 298 (1.3%) exceeded 25 ms. The original observations remain in the data.

These are real-time browser animation callbacks during an unseeded opening with no movement. An upgrade menu may appear. Host load, the early scene and timing can all affect the measurement. This does not establish sustained frame rate in a boss fight or performance on a physical phone.

## What changed in Agent Team

Estimate the whole handoff against solo, including repair delays and verification. The observations below support specific safeguards. We tested the four changes as a bundle, so their individual effects on full-build speed and cost remain unknown.

| Practice | Evidence from Mothlight | Guidance in the skill |
| --- | --- | --- |
| Keep repairs with the owner | In the separate same-defect exercise, Sol restored the original code in 3/3 copies and used fewer leader tokens. The extra acceptance check added time. | Return a reproducible issue to the same worker when the savings justify the wait. Specify expected and actual behavior and any exact values to preserve. Retest the integrated result. |
| Review by exception | Direct simulation reads fell to zero. Shared checks missed every deliberately disconnected mute key. | Begin with behavior. Read relevant source for failures, conflicting evidence or risk. Preserve mandatory review and independent checks. |
| Track two budgets | Two revised builds stayed below 30,000 leader tokens. Build 2 exceeded it despite zero simulation reads. | Track source reads and total leader input and output. Estimate the next large transfer. Use a patch when the change and matching context are shorter than the replacement. |
| Agree on a runnable test | The shared tests caught all 12 targeted simulation faults. The external damage check exposed the importance of starting conditions. | Both owners confirm a small test before coding and run it on delivery. Check the integrated user flow and verify starting conditions before rework. Use a checkable example for other work. |

The budgets and models used here are specific to this study. The approval rules remain unchanged. The standalone `SKILL.md` grew from 1,186 to 1,265 tokens with the same tokenizer (+79). The game comparison exercised the workflow through role prompts. It excludes loading the skill file itself.

## Recalculate locally

Python 3.10 or later and the standard library are sufficient. Run these commands from the handoffs directory. The six rates are Astra input/output, Sol input/output and Luna input/output, in units per thousand measured tokens.

```sh
python compare.py
python compare.py --changed-lines
python compare.py --checkpoint first --json
python compare.py --rates 1 4 .4 1.6 .15 .6
python repairs.py --rates 1 4 .4 1.6
python patches.py
python -m unittest test_handoffs
```

[Aggregated events](observations.json) retain each role's input and output counts and relative timestamps. The [per-build table](results.csv) covers both checkpoints with full transfers and changed lines. The separate [layout evidence](layout.json), [frame intervals](pacing.json), [mutation checks](mutations.json), [first balance replay](balance.json), [opening replay](opening.json), [third wave-one replay](pressure.json), [damage traces](immunity.json) and [repair records](repairs.json) support the diagnostics.

The timer starts when the working Astra opens the task and ends at verified submission, plus any subsequent timed review. External scoring and administration outside that window are excluded. We used js-tiktoken 1.0.21 and `o200k_base` to count each normalized harness command and response separately. The count includes exchanged code, instructions, tests, reports, budget responses and retries. It excludes the outside operator, model wrappers, screenshots as images, private reasoning, context replay and billing adjustments. A tool may assemble a full file from existing strings. The transfer count can therefore differ from generated text. None of the estimates is a provider bill. All roles use the same [game specification](../task.md), starter, shared Sound effects and external tests as before.
