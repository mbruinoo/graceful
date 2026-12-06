#!/usr/bin/env python3
"""Referee RR: independent core for refereeing spiderMix/REPORT.md.
A deal (README section 13): centre at label 0; spider with M edges; every edge has a number
1..M (each once); along each leg numbers strictly decrease outward; first edge of a leg goes up;
all M+1 labels distinct and inside [0, M].
Representation here: a deal = list of legs, each leg = list of vertex labels (centre 0 omitted)."""
import itertools, sys

def check(deal, M=None, base=0, lo=None, hi=None):
    """Check a deal (or a top block when base>0: labels and numbers must be exactly base+1..base+N).
    Returns (ok, reason)."""
    N = sum(len(l) for l in deal)
    if M is None: M = base + N
    nums, labs = [], []
    for leg in deal:
        prev, prevw = 0, None
        for j, x in enumerate(leg):
            w = x - prev
            if j == 0 and w <= 0: return False, 'first move not up'
            if w == 0: return False, 'zero'
            if prevw is not None and abs(w) >= prevw: return False, 'not decreasing'
            prevw = abs(w); nums.append(abs(w)); labs.append(x); prev = x
    want = list(range(base + 1, base + N + 1))
    if sorted(nums) != want: return False, 'numbers'
    if sorted(labs) != want: return False, 'labels'
    return True, 'ok'

def path_deal(L):
    """deal of the single leg of length L: 0, L, 1, L-1, 2, ..."""
    out, lo, hi, up = [], 1, L, True
    for _ in range(L):
        if up: out.append(hi); hi -= 1
        else: out.append(lo); lo += 1
        up = not up
    # labels: L,1,L-1,2,...  numbers L, L-1, ...
    return [out]

def all_deals(legs, base=0, limit=None):
    """Enumerate all deals (top blocks at offset base) of the multiset legs (list of lengths).
    Numbers handed out base+N down to base+1; legs of equal length treated as distinguishable
    but we break symmetry by requiring equal-length legs to start in decreasing first number."""
    legs = sorted(legs, reverse=True)
    N = sum(legs)
    used = set([0]) if base == 0 else set()
    # state per leg: tip, remaining, started(bool)
    tips = [0] * len(legs); rem = list(legs); paths = [[] for _ in legs]
    res = []
    def rec(c):
        if limit is not None and len(res) >= limit: return
        if c == base:
            res.append([list(p) for p in paths]); return
        seen_fresh = set()
        for t in range(len(legs)):
            if rem[t] == 0: continue
            fresh = (rem[t] == legs[t])
            if fresh:
                if legs[t] in seen_fresh: continue   # symmetry break among identical fresh legs
                seen_fresh.add(legs[t])
            for d in ((1,) if fresh else (1, -1)):
                x = tips[t] + d * c
                if x < base + 1 or x > base + N or x in used: continue
                # every leg still needs remaining numbers: a leg with r remaining needs r numbers < c ; fine globally
                used.add(x); old = tips[t]; tips[t] = x; rem[t] -= 1; paths[t].append(x)
                # feasibility: sum rem == c - base - 1
                rec(c - 1)
                paths[t].pop(); rem[t] += 1; tips[t] = old; used.discard(x)
    # numbers must be handed in decreasing order; total remaining equals c-base always (each number used once)
    rec(base + N)
    return res

def one_deal(legs, base=0):
    r = all_deals(legs, base, limit=1)
    return r[0] if r else None
