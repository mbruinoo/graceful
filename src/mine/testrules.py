#!/usr/bin/env python3
"""testrules.py FILE.. -- 'T feat>=3 feat<=2 ...' ...   T = L (rule claims live) or D (claims dead), CLS letter optional as L:A
For each rule and feature table: support and exceptions; also the exceptions with fewest dots (row number -> source row)."""
import sys, re, numpy as np
from tab import load
i = sys.argv.index("--"); files, rules = sys.argv[1:i], sys.argv[i + 1:]
def cond(X, ix, rule):
    m = np.ones(len(X), bool)
    for t in rule.split()[1:]:
        k, o, v = re.match(r"(\w+?)(<=|>=|!=|=)(\S+)$", t).groups(); x = X[:, ix[k]]; v = X[:, ix[v]] if v in ix else int(v)
        m &= x <= v if o == "<=" else x >= v if o == ">=" else x != v if o == "!=" else x == v
    return m
if __name__ == "__main__":
    for r in rules:
        want = 1 if r[0] == "L" else 0; cl = "TNBA".index(r[2]) if r[1] == ":" else -1; res = []; bad = None
        for f in files:
            ix, X = load(f); m = cond(X, ix, r)
            if cl >= 0: m &= X[:, 0] == cl
            if not m.any(): continue
            e = m & (X[:, 1] != want); res.append("%s %d/%d" % (re.sub(r".*/|\.tsv", "", f), e.sum(), m.sum()))
            if e.any() and bad is None:
                j = np.where(e)[0]; j = j[np.lexsort((X[j, ix["s"]], X[j, ix["n"]]))[0]]; src = f.replace("/x_", "/xr_").replace("/f_", "/s_")
                bad = open(src).read().split("\n")[j]
        print("%-6s %s\n    exceptions/support: %s%s" % ("SURV" if bad is None else "KILLED", r, "  ".join(res), "" if bad is None else "\n    first: " + bad.replace("\t", " | ")))
