import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lemma import hypotheses, construct, direct_check
D = "/home/user/graceful/src/attack2/explore/stems3/"
Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
for fn in ["certs_A3.jsonl", "certs_A4.jsonl", "certs_A3q1.jsonl"]:
    Js = {}; nl = 0; bad = []
    for line in open(D + fn):
        if not line.strip(): continue
        nl += 1
        d = json.loads(line)
        J, A, q, tau, beta = d["J"], d["A"], d["q"], d["tau"], d["beta"]
        core = [(p, [(bool(s), c) for s, c in lv], de) for p, lv, de in d["core"]]
        f = hypotheses(J, A, q, tau, beta, core)
        okM = []
        for M in range(q, Mmax + 1):
            m, e, _ = construct(J, A, q, tau, beta, core, M)
            r = direct_check(J, A, M, m, e)
            if r: bad.append((J, M, r))
        Js.setdefault(J, []).append(f)
        if f: bad.append((J, "hyp", f))
    print(fn, "lines", nl, "distinct J", sorted(Js), "fails", bad[:5], len(bad))
