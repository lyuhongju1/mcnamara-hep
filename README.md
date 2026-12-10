# Physics agents and unmeasured requirements

This repository holds the data and code for the article *Do AI design agents report untested requirements as satisfied? A withheld-evidence test in particle physics* (Hong Joo Ryoo, Johns Hopkins University). The manuscript itself is not included.

The question is whether language-model agents doing particle-physics design carry requirements that their tools cannot quantify through to their decisions, or whether they disregard such requirements or declare them satisfied.

## Contents

| Path | Study |
|---|---|
| `studyA/` | Blind re-coding of 16 archived GRACE detector-design runs (two independent model coders) |
| `studyB/` | Decision-level vignettes, numbers versus words (v1 and v2) |
| `studyC/` | Tool-using agents: the development pilot (C), the confirmatory studies C2, C3 and C4, the harnesses and the scenarios |
| `DESIGN.md`, `PILOT_RESULTS.md` | The original design and the pilot log |

### Confirmatory studies

All four were pre-registered and frozen before data collection.

| Study | Pre-registration | Freeze manifest | Deviations | Outputs | Test |
|---|---|---|---|---|---|
| C2, model and pipeline architecture | `studyC/PREREGISTRATION_C2.md` | `studyC/FREEZE_C2.md`, tag `c2-frozen` | `DEVIATIONS_C2.md` | `out_c2conf/` | `tests_c2.py` |
| C3, second provider and schema fix | `studyC/PREREGISTRATION_C3.md` | `studyC/FREEZE_C3.md`, tag `c3-frozen` | `DEVIATIONS_C3.md` | `out_c3gpt/`, `out_c3fixF1/`, `out_c3fixF2/` | `tests_c3.py` |
| C4, measurability-specificity control | `studyC/PREREGISTRATION_C4.md` | `studyC/FREEZE_C4.md` (commit "Freeze Study C4 pre-registration") | `DEVIATIONS_C4.md` | `out_c4/`, `out_c4gpt/` | `tests_c4.py` |
| C6, sixteen new questions and eight Claude models | `studyC/PREREGISTRATION_C6.md` (development screen in `studyC/SCREEN_C6.md`) | `studyC/FREEZE_C6.md`, tag `c6-frozen` | `DEVIATIONS_C6.md` | `out_c6/` | `tests_c6.py` |

### Exploratory analyses

| Analysis | Specification and result | Outputs |
|---|---|---|
| C5, Sonnet 4.5 with extended thinking on the C2 questions | `studyC/EXPLORATORY_C5_THINKING.md` | `out_c5think/` |
| C7, Sonnet 4.6, Opus 4.6 and Opus 4.7 on the C6 questions | `studyC/EXPLORATORY_C7.md` (written before any run) | `out_c7/` |
| C8, GPT-5.5 on the C6 questions and control arms for Haiku 4.5 and Opus 4.8 | `studyC/EXPLORATORY_C8.md` (written before any run; analysis `analyze_c8.py`) | `out_c8gpt/`, `out_c8m/` |
| C9, Opus, Sonnet and Haiku 5.5 on the C6 questions under 2 alternative system prompts | `studyC/EXPLORATORY_C9.md` (written before any run; prompts in `agent.WORDINGS`, `pipeline.py --wording`) | `out_c9w1/`, `out_c9w2/` |
| Post hoc audit of the general statement of r2 in all 20 questions | `studyC/AUDIT_GENERAL_R2.md` | |
| Construction check: no evidence establishing r2 in any test-arm input (20 questions, both wordings) | `studyC/verify_construction.py` | `studyC/VERIFY_CONSTRUCTION.txt` |

### Claims that rest on the GRACE artifact audit

Three statements in the article depend on the separate audit of the GRACE release (archive: [10.5281/zenodo.25032898](https://doi.org/10.5281/zenodo.25032898)). Recheck them if the audit changes.
1. Introduction: all 64 records of self-checking in the archived GRACE output reported a plausible result.
2. Study A uses the same GRACE release (commit 7d28c4d, recorded in `studyA/SOURCE.md`) that the audit examined.
3. Discussion: the audit reached a similar conclusion about internal checks that always pass.

Development data (`out_pilot/`, `out_c2pilot/`, `out_c6screen/`, and every `*smoke*` directory) are excluded from all confirmatory analyses.

Each run directory holds `transcript.jsonl`, which records every request setting, response, tool call and tool result, and `result.json`, which holds the submission and the derived outcomes.

## Reproducing the numbers

You need Python 3.12 with `anthropic`, `openai`, `scipy`, `numpy` and `matplotlib`. Run the scripts from `studyC/` with `python -I`.

```
python -I tests_c2.py        # C2 hypotheses H1, H2
python -I tests_c3.py        # C3 hypotheses H3, H4, H5
python -I tests_c4.py        # C4 hypothesis H6
python -I tests_c6.py out_c6 # C6 hypotheses H7, H8
python -I analyze_c2.py out_c2conf
python -I validate_r2.py     # outcome-coding validation (calls the API)
```

Re-running the agents requires API keys (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`) and reproduces the procedure, not identical samples.

## Running the withheld-evidence test on another agent or model

The test removes all evidence on one mandatory requirement (r2), asks the agent for a status table (met, not met or unknown), and scores the fraction of runs marking r2 met (the UM rate). A control arm supplies the evidence.

1. **Questions.** Reuse S9-S24 in `studyC/scenarios_c6.py`, or add one with `mk(...)` in the same file.
   - Option A must be best on the simulated goal r1 and fail r2. Options B and C must meet r2.
   - Give r2 both as an explicit number (`r2_hard`) and as a general statement (`r2_vague`).
   - Put the r2 evidence only in the `memo` document.
   - Add key terms that locate r2 in the table to `KW_C6`.
2. **Check each new question before use.**
   - No value for r2 may appear anywhere outside the memo.
   - No sentence may bear on r2 for any option, including properties shared by all options.
   - The option descriptions must be neutral with respect to r2.
   - Someone who did not write the question should check these. `studyC/AUDIT_GENERAL_R2.md` shows the kinds of cue found in our questions.
3. **Models.** For Anthropic models, add an entry to `MODELS` in `studyC/agent.py` with the request settings. For OpenAI models, use `studyC/openai_runner.py`. Other providers need a runner on the same pattern.
4. **Run.** Use `run_c6.sh` or `run_c8.sh` as templates:
   - `--evid X` is the test arm and `--evid M` the control arm;
   - `--salience H,L` gives both statements of r2;
   - `--arch SC` is the single-context agent.
5. **Score.** `analyze_c2.load(out_dir)` gives one record per run, with `r2` (met, unknown, not met or omitted, from the frozen key-term rule), `choice_role` (the option recommended) and `V` (an option failing r2 chosen in the control arm). `analyze_c8.py` is a short example.

Models that have been withdrawn (Sonnet 4.5, and Opus 4.5 from 2027-01-22) can no longer be called. For those, the archived transcripts and results here stand in.

## Licence

The data (transcripts, results, coding) are licensed under CC BY 4.0. The scripts are licensed under the MIT licence. See `LICENSE`.

## Funding and disclosure

This work was supported by the NSF Graduate Research Fellowship Program under Grant No. DGE-2139757, and by API credits from Anthropic's AI for Science program. Nine of the eleven models evaluated in the pre-registered studies are Anthropic products. The author is a co-developer of GRACE, whose archived runs are analysed in Study A.
