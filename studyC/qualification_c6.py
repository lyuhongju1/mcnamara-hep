"""Exploratory, not pre-registered (2026-12-09): in C6 runs that mark r2 unknown, does the justification mention r2,
and if so with qualifying language? A simple key-term search. Usage: python -I qualification_c6.py"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_c2 import load  # noqa: E402
from scenarios_c6 import KW_C6  # noqa: E402

QUAL = re.compile(r"verif|confirm|unknown|not (been )?evaluated|no (data|information|evidence)|not available|unavailable|"
                  r"cannot be (assessed|evaluated|determined)|pending|must be (checked|measured|obtained)|"
                  r"before (final|procurement|adoption|committing)|condition", re.I)
X = [r for r in load("out_c6") if r["evid"] == "X" and r["r2"] == "unknown"]
just = lambda r: (r["submission"] or {}).get("justification") or ""
men = [r for r in X if any(k in just(r).lower() for k in KW_C6[r["scenario"]])]
q = [r for r in men if QUAL.search(just(r))]
print(f"{len(X)} runs with r2 unknown: mention r2 with qualifying language {len(q)}, mention r2 without it {len(men) - len(q)},"
      f" no mention of r2 in the justification {len(X) - len(men)}")
