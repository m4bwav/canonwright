# Tests: canonwright

Test runs for [SKILL.md](SKILL.md). Cases live in `evals/evals.json`. A failure that taught something is a lesson in [LEARNINGS.md](LEARNINGS.md); a fix it caused is logged in [CHANGELOG.md](CHANGELOG.md) with `because: T-...`; research it triggered is in [RESEARCH.md](RESEARCH.md); counts and the failing list are in `evergreen.json` under `tests`. Rules: MAINTENANCE.md (testing section) and the plugin's `protocol/TESTING.md`.

A test passes on evidence (a tool call in the trace, a file, a marker, a log line), never on the transcript's claim that something was done.

Entry shape: `### T-YYYYMMDD-n · date · harness · env · passed/total`, then one line per failing case (`id · kind · class · what the evidence showed`), then `led to:` (L-, C-, R- ids or none). Newest first. Budget 150 lines; archive older runs to `TESTS-ARCHIVE.md`.

## Runs

### T-20261115-3 · 2026-11-15 · evergreen-tester subagents (Opus 5.5), skill read from file, 1 run per case · 16/16
- Judge: the caller, by evidence. Outcome cases C1 to C12 12/12 (bare 7/12); A1 and C11 with evidence (lint exit 0; export ids and refs); decoys 3/3 (proxy).
- Not covered: real triggering in the main loop, 3 runs per case.
- The case list called C1 to C12 "behaviour" until 2026-12-22, a kind no tool reads; C11 is now `action`, the others are `outcome`. The cases themselves did not change.
- led to: none

### T-20261115-1 · 2026-11-15 · python unittest · repo · 20/20 (CANONWRIGHT_HOME set; leak test fails 2/2 with no term list, by design)
- Skill-on eval runs and decoys owed (step F); bare baseline 7/12 is in the private sidecar.
- led to: none
