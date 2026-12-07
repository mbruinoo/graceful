#!/usr/bin/env python3
"""Referee check: build length-5 spider deals directly from the tables in
spiderEq5/REPORT.md (parsed from the markdown text, not from rule5.py) and
check each from the definition.  Usage: fromtables.py KMAX"""
import re, sys
REP = "/home/user/graceful/src/attack2/explore/spiderEq5/REPORT.md"

def parse():
    txt = open(REP, encoding="utf8").read().replace("−", "-")
    fams = {}
    cur = None
    for line in txt.splitlines():
        m = re.match(r"\*\*K = 3a\+(\d), m = 15a\+(\d+)\*\* \((.*)\)", line)
        if m:
            cur = int(m.group(1)); fams[cur] = {"m": int(m.group(2)), "ranges": m.group(3), "legs": {}}
            continue
        if line.startswith("**Small"):
            cur = None
        if cur and line.startswith("| ") and not line.startswith("| leg"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            name, nums, labs = cells
            fams[cur]["legs"][name] = ([e.strip() for e in nums.split(",")], [e.strip() for e in labs.split(",")])
    return fams

def ev(expr, a, u=None):
    e = re.sub(r"(\d)([au])", r"\1*\2", expr)
    return eval(e, {"a": a, "u": u})

def ranges(rtext, a):
    # e.g. "A, B, C for u = 1..a" / "A, B for u = 1..a; C for u = 1..a+1"
    out = {}
    for part in rtext.split(";"):
        m = re.match(r"\s*([A-C, ]+?) for u = 1\.\.(.+)\s*$", part)
        hi = ev(m.group(2).strip(), a)
        for g in m.group(1).replace(" ", "").split(","):
            out[g] = hi
    return out

def build(F, K):
    if K == 1:
        return [([5, 4, 3, 2, 1], [5, 1, 4, 2, 3])]
    if K == 2:
        return [([10, 4, 3, 2, 1], [10, 6, 3, 5, 4]), ([9, 8, 7, 6, 5], [9, 1, 8, 2, 7])]
    a, rr = divmod(K - 3, 3); r = rr + 3
    f = F[r]; rg = ranges(f["ranges"], a)
    assert ev("15a+%d" % f["m"], a) == 5 * K
    legs = []
    for name, (N, P) in f["legs"].items():
        if name[0] in "ABC":
            for u in range(1, rg[name[0]] + 1):
                legs.append(([ev(x, a, u) for x in N], [ev(x, a, u) for x in P]))
        else:
            legs.append(([ev(x, a) for x in N], [ev(x, a) for x in P]))
    return legs

def check(legs, K):
    m = 5 * K
    if len(legs) != K: return "count"
    if sorted(v for n, _ in legs for v in n) != list(range(1, m + 1)): return "numbers"
    if sorted(v for _, x in legs for v in x) != list(range(1, m + 1)): return "labels"
    for n, x in legs:
        if len(n) != 5 or len(x) != 5: return "len"
        prev = 0
        for i in range(5):
            if abs(x[i] - prev) != n[i]: return "move"
            if i and not n[i] < n[i - 1]: return "decrease"
            prev = x[i]
    return None

if __name__ == "__main__":
    F = parse()
    for r in F: print(r, F[r]["ranges"], sorted(F[r]["legs"]))
    Kmax = int(sys.argv[1])
    bad = [(K, c) for K in range(1, Kmax + 1) for c in [check(build(F, K), K)] if c]
    print("K = 1..%d:" % Kmax, "all valid" if not bad else bad[:10])
    if len(sys.argv) > 2:  # compare with rule5 (as sets of legs)
        sys.path.insert(0, "/home/user/graceful/src/attack2/explore/spiderEq5")
        import rule5
        diff = [K for K in range(1, Kmax + 1) if sorted(build(F, K)) != sorted(rule5.deal(K))]
        print("tables == rule5.deal for K = 1..%d:" % Kmax, not diff, diff[:5])
