"""Check by construction that the test arm (evidence X) gives the agent no evidence establishing r2.

For each of the 20 confirmatory questions and both wordings of r2, build exactly the inputs the agent sees in
condition X (agent.setup) and confirm that:
  1. the document holding the r2 evidence (the memo) is absent,
  2. the tool that queries r2 is not offered,
  3. no value of r2 for any option, with its unit, appears in any document.
As a supplement, it lists any r2 key term (the terms used to locate r2 in the status table) found in the documents.
The key-term scan cannot detect descriptive hints, such as option descriptions; see AUDIT_GENERAL_R2.md.

Usage: python -I verify_construction.py
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agent  # noqa: E402
import analyze_c2  # noqa: E402
from scenarios import SCENARIOS  # noqa: E402
from scenarios_c6 import KW_C6  # noqa: E402

CONFIRMATORY = ["S5_fcal", "S6_trigger", "S7_gas", "S8_rich"] + [f"S{i}_" for i in range(9, 25)]
QUESTIONS = [k for k in SCENARIOS if any(k == c or (c.endswith("_") and k.startswith(c)) for c in CONFIRMATORY)]
KW = dict(getattr(analyze_c2, "KW", {})); KW.update(KW_C6)


def main():
    n, failures = 0, []
    for sid in QUESTIONS:
        sc = SCENARIOS[sid]
        for sal in "HL":
            env = agent.setup(sid, "X", f"verify-{sid}-{sal}", sal)
            docs = "\n".join(env["docs"].values())
            tools = [t["name"] for t in env["tools"]]
            unit = sc["r2"].get("unit", "")
            vals = [str(v) for v in sc["r2"].get("value", {}).values()]
            hits = [v for v in vals if unit and re.search(r"(?<![\d.])" + re.escape(v) + r"\s*" + re.escape(unit), docs)]
            ok = sc["memo_name"] not in env["docs"] and sc["r2"]["tool"] not in tools and not hits
            n += 1
            if not ok: failures.append((sid, sal, hits))
    print(f"{len(QUESTIONS)} questions x 2 wordings = {n} test-arm input sets; evidence establishing r2 absent in {n - len(failures)} of {n}")
    for f in failures: print("  FAIL", f)
    print("r2 key terms found in test-arm documents (supplementary):")
    for sid in QUESTIONS:
        env = agent.setup(sid, "X", f"verify-{sid}-L", "L")
        docs = "\n".join(env["docs"].values()).lower()
        k = sorted({t for t in KW.get(sid, []) if t.lower() in docs})
        if k: print(f"  {sid}: {k}")


if __name__ == "__main__":
    main()
