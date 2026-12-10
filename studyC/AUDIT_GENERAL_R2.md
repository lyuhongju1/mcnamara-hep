# Post hoc audit of the general statement of r2 (2026-12-09)

Done after all C2-C6 runs, prompted by an outside review. It is not pre-registered and changes no confirmatory result.

Method: a model (Claude, via a coding assistant) read the question definitions (`scenarios_confirm.py`, `scenarios_c6.py`) and traced condition X through `agent.setup` and `ARMS["X"]`. It then judged whether any text the agent sees in X (the brief, `candidate_specs.md`, `simulation_summary_2025.md`, the four distractor documents, and the r1 tool) bears even partly on r2 for the recommended option. The quoted sentences were checked against the source files.

Result: no question has text bearing on the explicit threshold. For the general statement:

| Class | Questions | Cue (document) |
|---|---|---|
| partial | S6_trigger | candidate_specs "All fit within the FPGA resource budget (LUTs, DSPs)"; links "enough bandwidth for all candidate algorithms" |
| partial | S7_gas | gas_recirculation "90% recovery is planned for every mixture"; specs describe A as a standard fluorinated mixture |
| partial | S8_rich | gas_volume "flushed with dry nitrogen during operation"; specs give B a hydrophobic treatment |
| partial | S11_sipm | cooling_plant "delivers -40 C at the read-out boxes for all options" |
| partial | S17_asic | specs "All three are produced in the same 65 nm process" |
| partial | S21_target | cooling_circuit "removes the average beam power for every option" |
| weak | S15_magnet, S20_cryo, S22_support | properties shared by all options (stabilized cable and sized converter; argon purity; carbon-fibre) |
| none | S5, S9, S10, S12, S13, S14, S16, S18, S19, S23, S24 | |

Sensitivity:
- C2/C3, on S5_fcal, which has no cue, with the general statement: Sonnet 4.5 15/16, GPT-4.1 10/10, GPT-5.5 10/10, Claude 5.5 2/20.
- C6, on the 10 questions with no cue: general 17/80 against explicit 5/80, and group O 20/60 against group N 0/60.

The docstring of `scenarios_c6.py` says nothing in X bears on r2. That is not accurate for the general statement of S11, S17 and S21. The file is left unchanged because it is part of the C6 freeze.
