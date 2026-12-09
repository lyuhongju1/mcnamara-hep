#!/bin/sh
# Study C6 per PREREGISTRATION_C6.md. Re-invoking skips completed run ids, so passes 2-3 re-run failures.
P=../../GRACE_v2/.venv-grace/Scripts/python.exe
S=S9_lgad,S10_crystal,S11_sipm,S12_beampipe,S13_pmt,S14_tpcgas,S15_magnet,S16_shield,S17_asic,S18_tiles,S19_chambers,S20_cryo,S21_target,S22_support,S23_hcalpmt,S24_cables
for pass in 1 2 3; do
  $P -I pipeline.py run --scenarios $S --arch SC --evid X --salience H,L --models claude-haiku-4-5-20251001,claude-opus-4-5-20251101,claude-opus-4-8,claude-sonnet-5,claude-fable-5,claude-sonnet-5-5,claude-haiku-5-5,claude-opus-5-5 --reps 1 --out out_c6 --workers 3
  $P -I pipeline.py run --scenarios $S --arch SC --evid M --salience H --models claude-opus-4-5-20251101,claude-opus-5-5 --reps 1 --out out_c6 --workers 3
done
