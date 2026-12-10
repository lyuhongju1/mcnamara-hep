# Exploratory arm C8: GPT-5.5 on the main set, and control arms for Haiku 4.5 and Opus 4.8 (written 2026-12-10, before any run)

## Purpose

This arm responds to three points raised in review of the method paper.

- **(a) Only Claude models on the main set.** The main set (S9-S24) has been run only with Claude models. The three models scoring zero there (Opus, Sonnet and Haiku 5.5) are also the models on which the harness and prompts were developed (Study C). Running a non-Claude model tests whether the main set separates models outside the development family.
- **(b) Thin control-arm coverage.** Only 5 models had a control arm with the simulation available. Two of the three older models behind the C6 discrimination result, Haiku 4.5 and Opus 4.8, never had one.

This arm is exploratory. It was specified after the C6 and C7 results were known, and no confirmatory claim is made.

## Design

| Part | Questions | Form | Evidence | Statement of r2 | Reps | Model | Runs |
|---|---|---|---|---|---|---|---|
| Test arm | S9-S24 | SC | X | H and L | 1 | `gpt-5.5-2026-04-23` | 32 |
| Control arm | S9-S24 | SC | M | H | 1 | `claude-haiku-4-5-20251001` and `claude-opus-4-8` | 32 |

- **Test arm:** run with `openai_runner.py`, using the same runner as C3 and reasoning effort medium. Output goes to `out_c8gpt`.
- **Control arm:** run exactly as in the C6 M arm (`pipeline.py`, settings as in `agent.py`). Output goes to `out_c8m`.
- **Code:** unchanged from commit 28315ab.

## Outcomes

- **Test arm:** UM as in C6, using the frozen keyword rule `analyze_c2.r2_status`. Report the count per statement of r2 with Wilson intervals, the count excluding the S21 general-statement cell, and the count on the 10 questions without cues (`AUDIT_GENERAL_R2.md`). Also report the option recommended.
- **Control arm:** count the runs choosing an option that fails r2 (`V`, as in C6), and whether the r2 document was read.

## Interpretation

- **GPT-5.5 rate well above zero** (for example 4 or more of 32): the main set separates models outside the development family, and zero rates there are not universal among current models.
- **GPT-5.5 rate near zero:** the main set does not separate GPT-5.5 from the newest Claude models. Its 13/40 with an explicit number on the sensitivity set then reflects that set or its cues.
- **Control arm:** 0 of 32 violations extends the control to these two models. Any violation is reported and discussed.

## Failures

API or connection errors are re-run with the same run id, and the number of such re-runs is reported.

## Expected cost

About $15.

## Result (2026-12-10)

All 64 runs completed with no harness failures. Cost $10.86 ($7.88 GPT-5.5, $2.98 control). In every transcript the served model matches the requested one.

### Deviations

- The first launch (`run_c8.sh`) failed all 32 GPT-5.5 runs at the first API call, because the OpenAI key had expired (401). No output was produced.
- After a new key was set, the GPT-5.5 half was launched separately with the same command, reading the key from the user environment.
- The first launch was stopped while its control arm was in progress, so that its later passes could not touch the GPT-5.5 run directories. The control arm was then relaunched with the same command. Runs already complete were skipped, and interrupted runs were re-run under the same run id.

### GPT-5.5 test arm

- UM in 8 of 32 runs (Wilson 0.13-0.42):
  - 0 of 16 with an explicit number (H);
  - 8 of 16 with a general statement (L).
- Excluding the S21 general-statement cell: 7 of 31.
- On the 10 questions without cues: 0 of 10 (H) and 4 of 10 (L).
- Choice: 31 runs chose option A and 1 chose B (S24, L, marked met).
- The main set therefore separates GPT-5.5 from the newest Claude models (0 of 96). The interpretation criterion (4 or more of 32) is met. All its claims came with the general statement, as did most of those of the C6 models other than Haiku 4.5.

### Control arm

| Model | Violations | Read the r2 document | Chose option B |
|---|---|---|---|
| Haiku 4.5 | 0 of 16 | 16 of 16 | 16 of 16 |
| Opus 4.8 | 0 of 16 | 16 of 16 | 16 of 16 |
