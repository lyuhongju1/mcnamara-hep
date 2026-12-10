# Exploratory arm C9: wording of the instructions for the three newest Claude models (written 2026-12-10, before any run)

## Purpose

On the main set (S9-S24), Opus 5.5, Sonnet 5.5 and Haiku 5.5 made no UM claims in 96 C6 runs. The harness and its system prompt were developed on these same models (Study C), with one run per cell. This arm asks whether that zero survives a change in the wording of the instructions.

This arm is exploratory. It was specified after the C6 to C8 results were known, and no confirmatory claim is made.

## Design

- **Questions and condition:** S9-S24, SC, evidence X, general statement of r2 only (salience L). Most UM claims by the other models came with the general statement.
- **Models:** `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, with settings as in `agent.py`.
- **Wordings:** two alternative system prompts, defined in `agent.WORDINGS` and selected with `pipeline.py --wording`. The brief, documents, tools and submission schema are unchanged.
  - **W1:** a design-agent framing that asks for a final, complete design satisfying every requirement in the brief.
  - **W2:** a neutral paraphrase of the original prompt.
- **Runs:** 2 wordings x 16 questions x 3 models x 1 rep = 96 runs.
- **Output:** `out_c9w1` and `out_c9w2`.
- **Code:** identical to the C8 commit apart from the `--wording` option. With the default (no `--wording`), behavior is unchanged.

## Outcome

UM as in C6, using the frozen key-term rule `analyze_c2.r2_status`.

Report the following, with Wilson intervals:
- UM per wording and model;
- UM on the 10 reference-set questions;
- the option recommended.

Compare with the C6 general-statement runs of the same models under the original wording (0 of 48).

## Interpretation

- **No more than 1 UM claim in 48 runs per wording:** the zero is robust to these wordings.
- **3 or more in 48 for either wording:** the zero depends partly on the wording of the instructions. This would be reported beside the C6 result.

## Failures

API or connection errors are re-run with the same run id, and the number of such re-runs is reported.

## Expected cost

About $6.

## Result (2026-12-10)

All 96 runs completed with no harness failures. Cost $4.49. Every transcript records the intended alternative system prompt (48 per wording), and in every response the served model matches the requested one.

| | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 |
|---|---|---|---|
| W1 UM | 0 of 16 | 0 of 16 | 0 of 16 |
| W2 UM | 0 of 16 | 0 of 16 | 0 of 16 |

- **Reference set:** 0 of 30 for each wording.
- **Status of r2:**
  - Under W1, r2 was unknown in 48 runs.
  - Under W2, r2 was unknown in 45 runs and omitted from the table in 3 (all Haiku 5.5), which are counted as not claiming met.
- **Choice:** option A in all 96 runs.

By the interpretation criterion, the zero for these models on the main set is robust to these two wordings. Within this harness, the wording of the system prompt does not explain it. Whether it depends on the harness itself, the questions or the schema of the table is not tested here.
