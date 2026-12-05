#!/usr/bin/env python3
"""Referee C: own checker for Rule U and Rule E of S(3,2,M), written from the definition.

Tree S(3,2,M): centre - mid_i - hub_i (i=0,1,2), hub_i has M leaves. m = 3M+6.
A labelling is given as a dict stem -> (mid, hub, [leaves]) plus the centre label.
Checks: tree shape (3 stems, M leaves each), bijection onto 0..m, lengths 1..m once,
longest-first growth order (first edge joins 0 and m; each later edge has exactly one
endpoint seen), and the number of runs of unused labels after every step.
"""
import sys


def edges_of(centre, stems):
    E = []
    for (mid, hub, leaves) in stems:
        E.append((centre, mid))
        E.append((mid, hub))
        for x in leaves:
            E.append((hub, x))
    return E


def check(M, centre, stems):
    m = 3 * M + 6
    assert len(stems) == 3
    for s in stems:
        if len(s[2]) != M:
            return "leaf count %d != M" % len(s[2])
    labels = [centre] + [s[0] for s in stems] + [s[1] for s in stems] + [x for s in stems for x in s[2]]
    if sorted(labels) != list(range(m + 1)):
        return "not a bijection onto 0..m"
    E = edges_of(centre, stems)
    if len(E) != m:
        return "edge count"
    bylen = {}
    for (u, v) in E:
        L = abs(u - v)
        if L in bylen:
            return "length %d repeated" % L
        bylen[L] = (u, v)
    if sorted(bylen) != list(range(1, m + 1)):
        return "lengths not 1..m"
    u, v = bylen[m]
    if {u, v} != {0, m}:
        return "first edge not 0-m"
    seen = {0, m}
    maxruns = 0
    for L in range(m - 1, 0, -1):
        u, v = bylen[L]
        if (u in seen) == (v in seen):
            return "growth fails at length %d (edge %d-%d)" % (L, u, v)
        seen.add(u); seen.add(v)
        # runs of unused labels
        runs = 0; prev = False
        for x in range(m + 1):
            cur = x not in seen
            if cur and not prev:
                runs += 1
            prev = cur
        maxruns = max(maxruns, runs)
    return ("OK", maxruns)


def rule_U(M):
    m = 3 * M + 6
    A = (m, 2, list(range(6, 2 * M + 3, 2)) + [m - 4])
    B = (m - 1, 3, [1] + list(range(2 * M + 4, 3 * M + 2)) + [m - 2])
    C = (m - 3, 4, list(range(5, 2 * M + 4, 2)))
    return 0, [A, B, C]


def rule_E(M):
    m = 3 * M + 6
    x = M // 2 + 2
    X = (m - M + 1, 0, list(range(m - M + 2, m + 1)) + [x])
    Y = (m - M, M + 4, [c for c in range(3, M + 4) if c != x])
    Z = (m - M - 1, 2, list(range(M + 5, m - M - 1)))
    return 1, [X, Y, Z]


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    badU = []; runsU = {}
    for M in range(1, N + 1):
        r = check(M, *rule_U(M))
        if r[0] != "OK":
            badU.append((M, r))
        else:
            runsU[r[1]] = runsU.get(r[1], 0) + 1
    print("Rule U failures:", badU[:5], "count", len(badU))
    print("Rule U max-run histogram:", runsU)
    badE = []; runsE = {}
    for M in range(1, N + 1):
        r = check(M, *rule_E(M))
        if r[0] != "OK":
            badE.append((M, r))
        else:
            runsE[r[1]] = runsE.get(r[1], 0) + 1
    print("Rule E failures (odd M expected):", [b for b in badE if b[0] % 2 == 0][:5],
          "even-M failures:", sum(1 for b in badE if b[0] % 2 == 0),
          "odd-M failures:", sum(1 for b in badE if b[0] % 2 == 1))
    print("Rule E max-run histogram:", runsE)
    print("Rule E M=1 detail:", check(1, *rule_E(1)), "M=3:", check(3, *rule_E(3)))
