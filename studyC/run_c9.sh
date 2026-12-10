#!/bin/sh
# Exploratory arm C9 per EXPLORATORY_C9.md. Re-invoking skips completed run ids.
P=../../GRACE_v2/.venv-grace/Scripts/python.exe
S=S9_lgad,S10_crystal,S11_sipm,S12_beampipe,S13_pmt,S14_tpcgas,S15_magnet,S16_shield,S17_asic,S18_tiles,S19_chambers,S20_cryo,S21_target,S22_support,S23_hcalpmt,S24_cables
M=claude-opus-5-5,claude-sonnet-5-5,claude-haiku-5-5
for pass in 1 2 3; do
  for w in W1 W2; do
    $P -I pipeline.py run --scenarios $S --arch SC --evid X --salience L --models $M --reps 1 --wording $w --out out_c9$(echo $w | tr 'W' 'w') --workers 3
  done
done
