#!/usr/bin/env python3
"""Deliverable check for the fattened-ladder family.
For every stored base ladder (m0,h0) (../top3c/ladders.json, bases.json) and every g >= 0 with
m = (2g+1)m0 + g <= MMAX: fatten (README Thm 13 map, leg by leg), check from the definition that it is a
top block at offset m with 3h legs, h = (2g+1)h0, and that T = m+2h is a split; then insert the odd top
blocks F1(T), O(T,t) (t = 1..tmax) at T and check every resulting block (even k = 2m+7h+1+2t).
usage: fatcheck.py MMAX tmax"""
import sys, json, os
sys.dont_write_bytecode = True
from mycheck import is_block, is_split, insert, fatten, odd_top
MMAX = int(sys.argv[1]); tmax = int(sys.argv[2])
bases = {}
for fn in ("../top3c/ladders.json", "bases.json"):
    if os.path.exists(fn):
        for key, legs in json.load(open(fn)).items():
            m0, h0 = map(int, key.split(",")); bases[(m0, h0)] = [tuple(l) for l in legs]
nl = nb = 0; cover = {}
for (m0, h0), legs in sorted(bases.items()):
    assert h0 % 2 == 1 and is_block(m0, 3*h0, legs) and is_split(legs, m0 + 2*h0)
    g = 0
    while (2*g + 1)*m0 + g <= MMAX:
        w = 2*g + 1; m = w*m0 + g; h = w*h0; T = m + 2*h
        L = fatten(legs, g)
        assert is_block(m, 3*h, L) and is_split(L, T), (m0, g)
        nl += 1
        for t in range(tmax + 1):
            k = 3*h + 2*T + 1 + 2*t
            big = insert(L, T, odd_top(T, 2*T + 1 + 2*t))
            assert is_block(m, k, big) and k % 2 == 0; nb += 1
        th = 2*m + 7*h + 1
        if th < cover.get(m, 16*m + 8): cover[m] = th
        g += 1
print(f"bases: {sorted(bases)}")
print(f"ladders checked: {nl}; inserted even blocks checked: {nb}; m <= {MMAX}")
imp = sorted(m for m in cover if cover[m] < 16*m + 8)
print(f"offsets m <= {MMAX} with threshold below 16m+8: {len(imp)}")
print("ratio threshold/(16m+8) min/max over those:",
      round(min(cover[m]/(16*m+8) for m in imp), 3), round(max(cover[m]/(16*m+8) for m in imp), 3))
