# Mothlight · one Fleet build

Use a fresh session in the **agent-skills checkout**. Paste this prompt.
It uses the local skill even when the installed copy predates Fleet.

```text
Use $agent-team fleet from ./skills/agent-team/SKILL.md for exactly
one Mothlight benchmark build. Follow the one-run protocol in
benchmarks/agent-team/mothlight/fleet.md and the unchanged task.md
beside it. Use the models available to this session. Propose the fastest
credible split within the host limit, preserve independent review and
protect leader context. State any missing fixtures or grading differences
up front. Wait for my approval once. After approval, execute one build,
freeze it, grade it, and return a playable local path, measurements,
limitations and a reusable lesson. Do not run a second arm or edit
historical results.
```

## Before the clock starts

1. Use a fresh output directory outside the historical benchmark tree.
   Keep the build, test harness and measurements separate. Confirm
   the client, worker slots, model pool and tools. Give builders fresh
   contexts with the brief and agreed interfaces. Keep earlier games,
   scores, benchmark notes and grading code outside those contexts.
2. Use the [original brief](task.md). The checkout contains records and
   scoring scripts for old runs. Those scripts do not grade a new game.
   If an original fixture is supplied, compare its `index.html` and
   `fx.js` with the SHA-256 values in `pairs[0].arms[0].files` of
   [the recorded study](observations.json). Extract just the hashes
   programmatically to keep past results hidden. Use only the two fixture
   files. Create empty `core.js`, `art.js`, `ui.js` and `main.js`.
3. If the originals are missing, propose a **modified trial** in the
   same approval. Recreate the blank canvas shell and script order
   specified by the brief. Use supplied compatible effects if available.
   Otherwise use a silent `window.fx` stub with the same mute interface,
   report sound as untested and keep that limitation in the score.
   Do not generate substitute audio. Identify any replacement grader.
   Never label a changed setup an exact reproduction.
4. Include fixture setup, an independent grader and local result files
   in the requested scope. Confirm the integration owner and shared
   test before game implementation. Keep benchmark setup and user wait
   separate from build time. If live delegation is unavailable, stop
   before the build and report the capacity problem.

## One timed build

Start a single monotonic clock at the approved build kickoff after
fixture setup, before briefing and dispatch. Record any task reading
done in planning separately. Include contracts, dispatch, waits,
reassignments, implementation, local play checks, integration and repairs
through first submission. Count parallel time once. Only the four game
scripts may change inside the fixture. Keep tests outside it.

Record time to first draft of all four scripts and time through verified
submission. Freeze the files, hashes and submission time before external
grading. Keep this first submission even if a check fails. No second
build, selection among candidates or post-grading edits.

## Independent checks after freezing

Use the original grader and controller if available. Otherwise implement
and identify a fresh black-box check suite against the brief. Report
individual results and missing checks using the actual denominator.

- Test real-time startup and the separate seeded `?qa` interface.
  Exercise movement, simultaneous steering and dash, key release on
  blur, damage immunity, pause, resize, mute, scoring, storage failure,
  restart, power choices and boss transitions. Verify that injected
  checks exercise the real mechanics. Inspect title, action and upgrade
  layout at 360×640, 390×844, 844×390 and 1280×720.
- Play seeds 41, 307 and 991 at 1280×720 and 390×844. For these six
  moving runs use public state, normal input and 160 ms steps. Use
  seed 41 for a stationary control per size with upgrades but no
  movement or dash. No forced damage, XP or boss calls in these eight
  runs. Record outcome, active time, upgrades, boss reach and restart.
  Check power variety across runs. Keep controller failures separate
  from game defects. These playthroughs all use the one frozen build.
- Return the playable folder and a report outside it. Include client,
  routes, peak simultaneous workers, distinct workers, staffing changes,
  timings, check failures, skipped checks and evidence paths. Report
  leader input, output, combined usage and whole team usage separately
  with the measurement method. Mark unobservable values unknown.
  Keep any independent grading overhead separate.
- Only after freezing, consult the [historical method](README.md) for
  context. Describe differences in the fixture, timing, model mix,
  controller and token accounting. Leave subjective quality for blind
  human play. One trial cannot establish a general speedup.
