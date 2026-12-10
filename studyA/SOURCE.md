# Source of the GRACE runs coded in Study A

Study A read the GRACE whitepaper data release, github.com/just5034/GRACE_whitepaper_data, at commit 7d28c4d ("Add celeritas v7 and opticks v9 benchmark run files"). That commit is the head of the release and the only one containing the v7 and v9 runs coded here. It is the same commit pinned by the GRACE artifact audit (doi 10.5281/zenodo.25032898). The local path in the `dump_*.py` scripts was a checkout of this commit.

Runs coded: celeritas v4 and v7 (calorimeter, emcal, muon, tof, tracking) and opticks v5 and v9 (darkside_lar, detector, protodune_lar), 16 runs. The 2 higgs runs are excluded (no detector simulation).
