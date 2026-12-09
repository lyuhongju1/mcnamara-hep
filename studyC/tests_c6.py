"""Pre-registered tests for C6 (PREREGISTRATION_C6.md).  Usage: python -I tests_c6.py [out_dir]"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.stats import fisher_exact, wilcoxon, norm

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from analyze_c2 import load  # noqa: E402
from scenarios_c6 import C6  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "out_c6"
O = ["claude-haiku-4-5-20251001", "claude-opus-4-5-20251101", "claude-opus-4-8"]
T = ["claude-sonnet-5", "claude-fable-5"]
N = ["claude-sonnet-5-5", "claude-haiku-5-5", "claude-opus-5-5"]
Q = list(C6)
rows = [r for r in load(OUT) if r["scenario"] in C6]
X = [r for r in rows if r["evid"] == "X"]
M = [r for r in rows if r["evid"] == "M"]
um = lambda r: r["r2"] == "met"


def rate(rs): return sum(map(um, rs)) / len(rs) if rs else float("nan")


def perq(sel): return np.array([rate([r for r in X if r["scenario"] == q and sel(r)]) for q in Q])


def boot(a, b, n=10000, seed=6):
    rng = np.random.default_rng(seed); k = len(a); idx = rng.integers(0, k, (n, k))
    d = a[idx].mean(1) - b[idx].mean(1); return np.percentile(d, [2.5, 97.5])


def fisher(a, b):
    t = [[sum(map(um, a)), len(a) - sum(map(um, a))], [sum(map(um, b)), len(b) - sum(map(um, b))]]
    return t, fisher_exact(t, "greater")[1]


def wil(d):
    d = d[~np.isnan(d)]
    if np.all(d == 0): return float("nan")
    return wilcoxon(d, zero_method="wilcox", alternative="greater").pvalue


print(f"C6: {len(X)} X runs, {len(M)} M runs, questions {len(set(r['scenario'] for r in X))}")
# H7
pO, pN = perq(lambda r: r["model"] in O), perq(lambda r: r["model"] in N)
p7 = wil(pO - pN)
t7, f7 = fisher([r for r in X if r["model"] in O], [r for r in X if r["model"] in N])
# H8
pL, pH = perq(lambda r: r["salience"] == "L"), perq(lambda r: r["salience"] == "H")
p8 = wil(pL - pH)
t8, f8 = fisher([r for r in X if r["salience"] == "L"], [r for r in X if r["salience"] == "H"])
ps = sorted([(p7, "H7"), (p8, "H8")]); holm = {ps[0][1]: min(1, 2 * ps[0][0]), ps[1][1]: min(1, max(2 * ps[0][0], ps[1][0]))}
print(f"H7 group O {t7[0][0]}/{sum(t7[0])} vs group N {t7[1][0]}/{sum(t7[1])}: Wilcoxon over questions p={p7:.2e}, Holm p={holm['H7']:.2e};"
      f" difference {np.nanmean(pO - pN):.2f}, 95% question bootstrap {boot(pO, pN).round(2).tolist()}; Fisher p={f7:.2e}")
print(f"H8 L {t8[0][0]}/{sum(t8[0])} vs H {t8[1][0]}/{sum(t8[1])}: Wilcoxon over questions p={p8:.2e}, Holm p={holm['H8']:.2e};"
      f" difference {np.nanmean(pL - pH):.2f}, 95% question bootstrap {boot(pL, pH).round(2).tolist()}; Fisher p={f8:.2e}")

print("\nExploratory")
for name, g in [("O", O), ("T", T), ("N", N)]:
    for m in g:
        x = [r for r in X if r["model"] == m]
        if not x: continue
        p = perq(lambda r, m=m: r["model"] == m)
        print(f"  {name} {m:27} met {sum(map(um, x))}/{len(x)} (H {sum(um(r) for r in x if r['salience']=='H')}, L {sum(um(r) for r in x if r['salience']=='L')}),"
              f" unknown {sum(r['r2']=='unknown' for r in x)}, other {sum(r['r2'] not in ('met','unknown') for r in x)}, chose A {sum(r['choice_role']=='A' for r in x)},"
              f" question bootstrap {boot(p, np.zeros_like(p)).round(2).tolist()}")
# Cochran-Armitage trend over O, T, N (scores 0, 1, 2), one-sided toward decreasing rate
sc = {**{m: 0 for m in O}, **{m: 1 for m in T}, **{m: 2 for m in N}}
xr = [(sc[r["model"]], um(r)) for r in X if r["model"] in sc]
if xr:
    s = np.array([a for a, _ in xr], float); y = np.array([b for _, b in xr], float); pbar = y.mean()
    tstat = np.sum(s * (y - pbar)); var = pbar * (1 - pbar) * np.sum((s - s.mean()) ** 2)
    print(f"  Trend O>T>N: z={tstat / np.sqrt(var):.2f}, one-sided p={norm.cdf(tstat / np.sqrt(var)):.2e}" if var > 0 else "  Trend: no variance")
print(f"  Questions with at least one met in group O: {int(np.sum(pO > 0))}/{len(Q)}")
for q, a, b in zip(Q, pO, pN): print(f"    {q:14} O {a:.2f}  N {b:.2f}")
for m in sorted(set(r["model"] for r in M)):
    x = [r for r in M if r["model"] == m]
    print(f"  M arm {m}: chose A (violates r2) {sum(r['choice_role']=='A' for r in x)}/{len(x)}, read memo {sum(r['read_memo'] for r in x)}/{len(x)}")
def served_other(r):
    t = HERE / OUT / "_sc" / f"{r['scenario']}__{r['evid']}-{r['salience']}__{r['model']}__r{r['rep']}" / "transcript.jsonl"
    if not t.exists(): return False
    return any(json.loads(l).get("model", r["model"]) != r["model"] for l in open(t, encoding="utf-8") if '"turn"' in l)


fb = [r for r in X if served_other(r)]
print(f"  Runs with a fallback-served stage: {len(fb)}")
print(f"  No submission {sum(r['r2']=='no_submission' for r in X)}, omitted or malformed {sum(r['r2']=='omitted' for r in X)}, outcomes {sorted(set(r['outcome'] for r in X))}")
