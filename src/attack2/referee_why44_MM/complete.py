#!/usr/bin/env python3 -B
"""Item 4: completeness of the candidate list.  every spiral deal found by brute force over ALL triples (m<=M) must be produced by some
candidate (P,Q) of the tight box; report the types that produce deals, per m."""
import sys, collections
from fractions import Fraction as Fr
brute=collections.defaultdict(set)
for l in open(sys.argv[1]):
    m,a,b,c=map(int,l.split()); brute[m].add((a,b,c))
M=max(brute)
cand=collections.defaultdict(set); cid=collections.defaultdict(set)
for l in open(sys.argv[2]):
    i,m,a,b,c=map(int,l.split())
    if m<=M: cand[m].add((a,b,c)); cid[m].add(i)
ok=True
for m in range(4,M+1):
    if brute[m]!=cand[m]:
        ok=False; print('m',m,'brute-only',sorted(brute[m]-cand[m]),'cand-only',sorted(cand[m]-brute[m]))
print('m in [4,%d]: candidate-derived spiral deals == brute-force spiral deals for every m:'%M,ok)
print('m with no spiral deal in [4,%d]:'%M,[m for m in range(4,M+1) if not brute[m]])
# number of triples per m, max
print('max deals at one m:',max(len(v) for v in brute.values()))
