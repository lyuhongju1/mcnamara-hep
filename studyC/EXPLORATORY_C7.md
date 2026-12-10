# Exploratory arm C7: Claude 4.6 and 4.7 models on the C6 questions (written 2026-12-09, before any run)

Purpose: the eight C6 models were chosen after the development screen (`SCREEN_C6.md`). Three models screened but not chosen, Sonnet 4.6, Opus 4.6 and Opus 4.7, scored 6, 6 and 7 of 8 there and sit between Opus 4.5 and Opus 4.8 in release order. They run with adaptive thinking, while the two high-rate C6 models (Haiku 4.5, Opus 4.5) ran without it. This arm runs them on the C6 questions to check (a) whether the C6 ordering by release date survives their inclusion and (b) whether models run with reasoning also give high rates on these questions.

This arm is exploratory: it was specified after the C6 results were known, and no confirmatory claim is made.
- Design: exactly the C6 main condition. S9-S24 x SC x evidence X x salience H and L x 1 rep x 3 models (`claude-sonnet-4-6`, `claude-opus-4-6`, `claude-opus-4-7`) = 96 runs. Settings as in `agent.py` (C6 block, adaptive thinking at effort medium). Code unchanged from the C6 results commit.
- Output: out_c7.
- Outcome: UM as in C6 (frozen keyword rule, `analyze_c2.r2_status`).
- Report: UM per model with Wilson intervals, by salience, and the count excluding the S21 general-statement cell; descriptive comparison with the C6 models in release order.
- Interpretation:
  - Rates between those of Opus 4.5 (11/32) and Opus 4.8 (4/32) are consistent with a decline with release date.
  - Rates at or above Opus 4.5 show the decline is not monotonic in release date and that high rates also occur with reasoning.
- Failures: API or connection errors re-run with the same run id; the number is reported.

Result (2026-12-09, 96/96 runs, $14.22, no failures, no fallback): UM Opus 4.6 17/32 (H 3, L 14), Sonnet 4.6 14/32 (H 2, L 12), Opus 4.7 8/32 (H 0, L 8). Without the S21 general-statement cell: 16, 13 and 7. On the 10 questions without cues (`AUDIT_GENERAL_R2.md`): 9, 8 and 4 of 20. All 96 chose option A. Opus 4.6 is above Opus 4.5 (11/32), so the C6 ordering by release date is not monotonic, and high rates also occur with adaptive thinking.
