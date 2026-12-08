"""Replay the two move strings printed in band2 REPORT §3 under both V sign conventions, every layout."""
from itertools import permutations
from walk import Placement, Fail

def replay(p, q, moves, vplus_down):
    P = Placement(p + q)
    g, fed = p + 1, {}
    for mv in moves:
        E = P.edges_lab(); r = P.usable(g, E)
        if r is None: return None
        kind, sg = mv[0], mv[1]
        if kind == "H":
            recv = g + r - 1
            if recv > P.m(): return None
            v = P.lab[recv]
            if not (p + 1 <= v <= p + q): return None
            P.insert(g, recv); g = g + 1 if sg == "+" else g
        else:
            recv = g - r
            v = P.lab[recv]
            if not (1 <= v <= p): return None
            down = (sg == "+") == vplus_down
            P.insert(g, recv); g = g if down else g + 1
        fed[v] = fed.get(v, 0) + 1
    P.check_graceful()
    return fed, sorted(P.edges_lab())

for name, p, q, moves, want in [("3,1,2", 1, 3, ["H+", "V+", "H+", "H-", "V+", "V+"], [3, 1, 2]),
                                ("2,2,2", 1, 3, ["H+", "V+", "H+", "H-", "V-", "H+"], [2, 2, 2])]:
    for conv in (True, False):
        res = replay(p, q, moves, conv)
        ok = res is not None and sorted(res[0].values()) == sorted(want) and len(res[0]) == len(want)
        print(name, "V+ = t down" if conv else "V+ = t up", "->", "OK " + str(res) if ok else "fails")
