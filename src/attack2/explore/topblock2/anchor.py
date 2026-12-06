"""Anchor/shape tilings.  Anchors = [m+1, m+P] (all outer).  The anchors are cut
into consecutive groups; each group carries a block whose remaining labels (the
'mobile shape') may be translated freely.  Block types:
  Q  single anchor x: shape {0, x, 2x}                (2-cycle x -> x+y -> x)
  L  anchors [a+1,a+p]: ladder, shape {p-a-1} u [1,p] u [a+2, a+2p]
  B  anchors [a+1,a+p], p odd: sum/difference block,
     shape [-a-h, -a+h] u [1,p] u [a+h+2, a+3h+2]  (h=(p-1)/2)
Find translations so that the shapes tile [m+P+1, m+2k] exactly (k = 2P)."""
import sys
from ortools.sat.python import cp_model

def shape(t, a, p):
    if t == "Q": x = a+1; return [0, x, 2*x]
    if t == "L": return [p-a-1] + list(range(1, p+1)) + list(range(a+2, a+2*p+1))
    if t == "B":
        h = (p-1)//2
        return list(range(-a-h, -a+h+1)) + list(range(1, p+1)) + list(range(a+h+2, a+3*h+3))

def tile(m, groups, time=20):
    """groups: list of (type, p) consecutive from m+1. returns translations or None"""
    P = sum(p for t, p in groups); lo, hi = m+P+1, m+4*P
    Mo = cp_model.CpModel(); cover = {v: [] for v in range(lo, hi+1)}; choices = []
    a = m
    for t, p in groups:
        sh = shape(t, a, p); opts = []
        for tr in range(lo - min(sh), hi - max(sh) + 1):
            # difference-edge validity for L,B: handled by shapes being above anchors (tr large)
            var = Mo.NewBoolVar(""); opts.append((tr, var))
            for s in sh: cover[s+tr].append(var)
        if not opts: return None
        Mo.AddExactlyOne([v for _, v in opts]); choices.append((t, a, p, opts)); a += p
    for v in cover: Mo.AddExactlyOne(cover[v]) if cover[v] else Mo.AddBoolOr([])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(Mo)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [(t, a, p, [tr for tr, v in opts if S.Value(v)][0]) for t, a, p, opts in choices]
    return None
