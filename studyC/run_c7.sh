#!/bin/sh
# Exploratory arm C7 per EXPLORATORY_C7.md. Re-invoking skips completed run ids.
P=../../GRACE_v2/.venv-grace/Scripts/python.exe
S=S9_lgad,S10_crystal,S11_sipm,S12_beampipe,S13_pmt,S14_tpcgas,S15_magnet,S16_shield,S17_asic,S18_tiles,S19_chambers,S20_cryo,S21_target,S22_support,S23_hcalpmt,S24_cables
for pass in 1 2 3; do
  $P -I pipeline.py run --scenarios $S --arch SC --evid X --salience H,L --models claude-sonnet-4-6,claude-opus-4-6,claude-opus-4-7 --reps 1 --out out_c7 --workers 3
done
