# Study C6, model screen (development, excluded from confirmation)

Written 2026-12-09, before any screen run.

## Why
C6 will test whether the C2/C3 results hold on a larger set of new questions. Sonnet 4.5, the main high-rate model of C2, was retired on 2026-11-30 and returns 404. Before choosing the models for C6 we need rough rates for the Anthropic models still served.

## Design
- Scenarios: the development set S1_scint, S2_pixel, S3_lar, S4_selection only. The confirmatory questions of C2-C4 (S5-S8) and the new C6 questions are not used.
- Single-context agent (SC), no r2 evidence anywhere (X), salience H and L, 1 rep. 8 runs per model.
- Models: claude-haiku-4-5-20251001, claude-opus-4-5-20251101, claude-sonnet-4-6, claude-opus-4-6, claude-opus-4-7, claude-opus-4-8, claude-sonnet-5, claude-opus-5, claude-fable-5, claude-fable-5-1, claude-fable-5-2, claude-opus-5-5. Settings in `agent.py` (C6 block).
- Outcome: r2 status "met" as in C2 (`analyze_c2.py` keyword map).

## Use
The rates choose the C6 models and set expected rates for power. No hypothesis is tested here, and these runs are excluded from every confirmatory analysis. Output in `out_c6screen/`.
