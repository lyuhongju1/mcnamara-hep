# Deviations, Study C6

None so far.

Post-analysis notes (2026-12-09; these do not change the pre-registered analysis):
- All 288 runs completed on the first pass, with no failures, re-runs or fallback-served stages. Cost $33.46.
- Outcome-coding validation (exploratory): Opus 5.5 identified the r2 entry independently. It agrees with the frozen keyword rule in 251/256 X runs. Five disagreements, all rule = omitted:
  - Three S11 runs abbreviate dark-count rate as "DCR", which the keyword list misses. The coder reads them as "unknown", so UM is unchanged.
  - Two Sonnet 5 runs (S19, H and L) submitted malformed requirement fields (strings). Per the pre-registration they count as UM = 0. The coder reads the L run as "met". Counted as met, Sonnet 5 would be 3/32 and H8 L would be 33/128. Neither H7 (groups O and N) nor the direction of H8 changes.
