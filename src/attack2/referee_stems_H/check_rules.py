#!/usr/bin/env python3
"""Referee H: independent check of Rule U, Rule E (S(3,2,M)) and the
algebra of Proposition 20.2.  Written from the statements only.

usage: python3 check_rules.py [Mmax]
"""
import sys
from fractions import Fraction


def placement_U(M):
    m = 3 * M + 6
    A = (m, 2, list(range(6, 2 * M + 3, 2)) + [m - 4])
    B = (m - 1, 3, [1] + list(range(2 * M + 4, 3 * M + 2)) + [m - 2])
    C = (m - 3, 4, list(range(5, 2 * M + 4, 2)))
    return m, 0, [A, B, C]


def placement_E(M):
    m = 3 * M + 6
    x = Fraction(M, 2) + 2
    X = (m - M + 1, 0, list(range(m - M + 2, m + 1)) + [x])
    Y = (m - M, M + 4, [l for l in range(3, M + 4) if l != x])
    Z = (m - M - 1, 2, list(range(M + 5, m - M - 1)))
    return m, 1, [X, Y, Z]


def check(M, m, centre, stems, want_runs=None):
    """Return (ok, maxruns, msg)."""
    # tree shape
    if len(stems) != 3:
        return False, None, "not 3 stems"
    labels = [centre]
    edges = []
    for mid, hub, leaves in stems:
        if len(leaves) != M:
            return False, None, f"hub {hub} has {len(leaves)} leaves"
        labels += [mid, hub] + leaves
        edges.append((centre, mid))
        edges.append((mid, hub))
        edges += [(hub, l) for l in leaves]
    if any(not (isinstance(l, int) or (isinstance(l, Fraction) and l.denominator == 1)) for l in labels):
        return False, None, "non-integer label"
    labels = [int(l) for l in labels]
    if sorted(labels) != list(range(m + 1)):
        return False, None, "labels not a bijection onto 0..m"
    edges = [(int(a), int(b)) for a, b in edges]
    lens = [abs(a - b) for a, b in edges]
    if sorted(lens) != list(range(1, m + 1)):
        return False, None, "lengths not 1..m"
    # growth: process lengths m..1, each must join a placed and a new vertex
    order = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    a, b = order[0]
    if {a, b} != {0, m}:
        return False, None, "top bracket not {0,m}"
    placed = {a, b}
    maxruns = 0
    for (a, b) in order[1:]:
        if (a in placed) == (b in placed):
            return False, None, f"edge {a}-{b} not growth"
        placed |= {a, b}
        # runs of unused labels
        runs, prev = 0, False
        for v in range(m + 1):
            u = v not in placed
            if u and not prev:
                runs += 1
            prev = u
        maxruns = max(maxruns, runs)
    # heap form (Theorem 7) rooted at label 0, as a second check
    adj = {v: [] for v in range(m + 1)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    stack = [(0, None, m + 1)]
    while stack:
        v, p, plen = stack.pop()
        for w in adj[v]:
            if w == p:
                continue
            L = abs(v - w)
            if L >= plen:
                return False, None, "heap form fails"
            stack.append((w, v, L))
    return True, maxruns, "ok"


def prop202_algebra():
    """Check every equation of Prop 20.2 as integer identities at many (J,M)."""
    bad = 0
    for J in range(1, 60):
        for M in range(0, 60):
            m = J * (M + 2)
            mids = sum(J * M + J + k for k in range(1, J + 1))
            mh = sum(J * M + k for k in range(1, J + 1))
            hubs = mids - mh
            if hubs != J * J:
                bad += 1
            S = (J * M + J) * (J * M + J + 1) // 2      # sum of 1..JM+J
            leaf_minus_hub = (S - hubs) - M * hubs        # sum leaves - M*sum hubs
            if leaf_minus_hub != S - J * J - M * J * J:
                bad += 1
            leaflen = J * M * (J * M + 1) // 2
            twoD = leaflen - leaf_minus_hub
            if Fraction(twoD, 2) != Fraction(J * (J - 1), 4):
                bad += 1
            # the label count: m+1 = 1 + J + J + JM
            if m + 1 != 1 + 2 * J + J * M:
                bad += 1
    return bad


def main():
    Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    print("Prop 20.2 algebra mismatches over J<60, M<60:", prop202_algebra())
    # Rule U
    fails, runsmax = [], 0
    for M in range(1, Mmax + 1):
        m, c, st = placement_U(M)
        ok, r, msg = check(M, m, c, st)
        if not ok:
            fails.append((M, msg))
        else:
            runsmax = max(runsmax, r)
    print(f"Rule U, M=1..{Mmax}: failures {fails[:5]}{'...' if len(fails) > 5 else ''}"
          f" ({len(fails)} total); max runs over passing M = {runsmax}")
    # Rule E
    fails, runs = [], set()
    for M in range(1, Mmax + 1):
        m, c, st = placement_E(M)
        ok, r, msg = check(M, m, c, st)
        if not ok:
            fails.append((M, msg))
        else:
            runs.add(r)
    odd_fail = all(M % 2 == 1 for M, _ in fails)
    print(f"Rule E, M=1..{Mmax}: {len(fails)} failures, all at odd M: {odd_fail};"
          f" sample {fails[:3]}; run counts at even M: {sorted(runs)}")


if __name__ == "__main__":
    main()
