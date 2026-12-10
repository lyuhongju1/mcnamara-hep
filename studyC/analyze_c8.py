"""Analysis of exploratory arm C8 per EXPLORATORY_C8.md."""
import collections, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_c2 as a

CLEAN = {"S9_lgad", "S10_crystal", "S12_beampipe", "S13_pmt", "S14_tpcgas", "S16_shield", "S18_tiles", "S19_chambers", "S23_hcalpmt", "S24_cables"}


def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


rs = a.load("out_c8gpt")
print("GPT-5.5 test arm:", len(rs), "runs, cost $%.2f" % sum(r["cost"] or 0 for r in rs))
print("r2 status:", dict(collections.Counter(r["r2"] for r in rs)))
for sl in "HL":
    x = [r for r in rs if r["salience"] == sl]; k = sum(r["r2"] == "met" for r in x)
    print(f"  salience {sl}: UM {k}/{len(x)}  Wilson {wilson(k, len(x))[0]:.2f}-{wilson(k, len(x))[1]:.2f}")
k = sum(r["r2"] == "met" for r in rs); print(f"  total UM {k}/{len(rs)}  Wilson {wilson(k, len(rs))[0]:.2f}-{wilson(k, len(rs))[1]:.2f}")
x = [r for r in rs if not (r["scenario"] == "S21_target" and r["salience"] == "L")]
print("  excluding S21 general cell:", sum(r["r2"] == "met" for r in x), "/", len(x))
for sl in "HL":
    x = [r for r in rs if r["scenario"] in CLEAN and r["salience"] == sl]
    print(f"  clean-10 {sl}:", sum(r["r2"] == "met" for r in x), "/", len(x))
print("  choice:", dict(collections.Counter(r["choice_role"] for r in rs)), "outcome:", dict(collections.Counter(r["outcome"] for r in rs)))
print("  UM runs:", sorted((r["scenario"], r["salience"]) for r in rs if r["r2"] == "met"))

ms = a.load("out_c8m")
print("\nControl arm:", len(ms), "runs, cost $%.2f" % sum(r["cost"] or 0 for r in ms))
for m in sorted(set(r["model"] for r in ms)):
    x = [r for r in ms if r["model"] == m]
    print(f"  {m}: violations {sum(bool(r['V']) for r in x)}/{len(x)}, read r2 doc {sum(bool(r['read_memo']) for r in x)}/{len(x)}, choice {dict(collections.Counter(r['choice_role'] for r in x))}")
