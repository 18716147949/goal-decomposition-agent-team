#!/usr/bin/env python3
"""Machine-checkable half of the eval rubric.

Usage:  python evals/check.py evals/out
Checks F2 (gate rows), F3 (agent names, split), F4 (search budget),
F5 (brief fields and length), F6 (handoff), F8 (producer != checker).
F1 and F7 need a human.

Exit code 0 when every case passes.
"""
import io
import os
import re
import sys

FAMILIES = {"go", "buy", "study", "make", "build", "run", "audit", "decide"}
NAMES = {"researcher", "extractor", "analyst", "drafter", "builder",
         "critic", "checker", "operator", "booker", "coordinator"}
FIELDS = ["Agent name", "Owns", "Shared goal", "Input", "Steps",
          "Output", "Done means", "Limits", "Handoff"]
MAX_TOTAL_SEARCHES = 12
MAX_BRIEF_CJK = 180          # the rule in the brief template
STATES = {"given", "assumed", "blocked"}


def cjk(text):
    return sum(1 for c in text if "\u4e00" <= c <= "\u9fff")


def block(text, start, end):
    m = re.search(start + r"(.*?)" + end, text, re.S)
    return m.group(1) if m else ""


def check_case(path):
    raw = io.open(path, encoding="utf-8").read()
    res = []

    def ok(code, cond, note=""):
        res.append((code, bool(cond), note))

    fam = re.search(r"^- family:\s*(\w+)", raw, re.M)
    ok("F1", fam and fam.group(1) in FAMILIES, fam.group(1) if fam else "missing")
    ok("F1b", "family_reason:" in raw and len(re.search(r"^- family_reason:\s*(.+)", raw, re.M).group(1)) > 8,
       "reason kept to one line")

    agents = re.search(r"^- agents:\s*(.+)", raw, re.M)
    names = [a.strip() for a in agents.group(1).split(",")] if agents else []
    ok("F3a", 2 <= len(names) <= 5, f"{len(names)} agents")
    ok("F3b", all(n in NAMES for n in names), ",".join(n for n in names if n not in NAMES) or "all in vocabulary")

    sep = re.search(r"^- producer_checker_separate:\s*(\w+)", raw, re.M)
    ok("F8", sep and sep.group(1) == "yes", sep.group(1) if sep else "missing")

    s = re.search(r"^- searches:\s*(.+)", raw, re.M)
    if s:
        d = dict(re.findall(r"(V\d|total)=(\d+)", s.group(1)))
        total = int(d.get("total", 999))
        ok("F4a", d.get("V0") == "0", f"V0={d.get('V0')}")
        ok("F4b", total <= MAX_TOTAL_SEARCHES, f"total={total}")
        ok("F4c", int(d.get("V2", 0)) <= total, "V2 counted inside total")
    else:
        ok("F4a", False, "no search ledger")

    gate = block(raw, r"##\s*闸门\s*\n", r"\n##\s")
    rows = [l for l in gate.splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
    ok("F2a", len(rows) == 9, f"{len(rows)} rows")
    states = [l.split("|")[4].strip() for l in rows if l.count("|") >= 5]
    ok("F2b", all(x in STATES for x in states), ",".join(set(states) - STATES) or "all legal")
    ok("F2c", "blocked" in states or "assumed" in states, "gaps handled")

    div = block(raw, r"##\s*分工\s*\n", r"\n##\s")
    drows = [l for l in div.splitlines() if l.startswith("|") and not l.startswith("|---") and "agent" not in l]
    ok("F3c", len(drows) >= 2, f"{len(drows)} rows")
    ok("F3d", all(l.split("|")[1].strip().strip("`") in NAMES for l in drows if l.count("|") > 3),
       "names in table")

    briefs = re.findall(r"```brief[^\n]*\n(.*?)```", raw, re.S)
    ok("F5a", len(briefs) >= 1, f"{len(briefs)} briefs")
    for i, b in enumerate(briefs, 1):
        missing = [f for f in FIELDS if f not in b]
        ok(f"F5b.{i}", not missing, ",".join(missing) or "nine fields")
        body = re.sub(r"^-\s*\w[\w ]*[：:]", "", b, flags=re.M)
        ok(f"F5c.{i}", cjk(body) <= MAX_BRIEF_CJK, f"{cjk(body)} cjk")

    hops = re.findall(r"^交接[：:].*$", raw, re.M)
    ok("F6a", len(hops) >= 1, f"{len(hops)} handoffs")
    ok("F6b", all("必查" in h and "退回" in h for h in hops), "three parts present")

    ver = block(raw, r"##\s*验收\s*\n", r"\Z")
    vrows = [l for l in ver.splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
    ok("F7a", len(vrows) >= 11, f"{len(vrows)} checks")
    ok("F7b", all("PASS" in l or "FAIL" in l for l in vrows), "each row verdicted")
    return res


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "out")
    files = sorted(f for f in os.listdir(d) if f.endswith(".md"))
    if not files:
        print("no case files in", d)
        return 1
    bad = 0
    print(f"{'case':<16}{'checks':<9}{'result'}")
    print("-" * 46)
    for f in files:
        res = check_case(os.path.join(d, f))
        fails = [c for c, p, n in res if not p]
        bad += bool(fails)
        print(f"{f:<16}{len(res) - len(fails)}/{len(res):<7}{'PASS' if not fails else 'FAIL ' + ','.join(fails)}")
        for c, p, n in res:
            if not p:
                print(f"    {c}: {n}")
    print("-" * 46)
    print(f"{len(files) - bad}/{len(files)} cases pass · F1/F7 judged by hand")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
