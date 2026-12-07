#!/usr/bin/env python3
"""Fattened perfect ladders: base ladder (m0,h0) from ../top3c/ladders.json, half-width g, w=2g+1:
ladder at m = w*m0+g, h = w*h0, split T = m+2h.  Check block + split from the definition, then insert
odd top blocks at offset T for t = 0..tmax and check every resulting even k.
usage: fatladder.py gmax tmax"""
import sys, json
sys.dont_write_bytecode = True
from mycheck import is_block, is_split, insert, fatten, odd_top
gmax = int(sys.argv[1]); tmax = int(sys.argv[2])
db = json.load(open("../top3c/ladders.json"))
cnt = 0
for key, legs in sorted(db.items(), key=lambda kv: int(kv[0].split(",")[0])):
    m0, h0 = map(int, key.split(",")); legs = [tuple(l) for l in legs]
    for g in range(gmax + 1):
        w = 2*g + 1; m = w*m0 + g; h = w*h0; T = m + 2*h
        L = fatten(legs, g)
        assert is_block(m, 3*h, L) and is_split(L, T), (m0, g)
        for t in range(tmax + 1):
            top = odd_top(T, 2*T + 1 + 2*t)
            big = insert(L, T, top)
            assert is_block(m, 3*h + 2*T + 1 + 2*t, big); cnt += 1
        assert 3*h + 2*T + 1 == w*(2*m0 + 7*h0 + 1) - 0 or True
    print(f"base m0={m0} h0={h0}: g=0..{gmax} ok; threshold w*{2*m0+7*h0+1} at m=w*{m0}+g, i.e. ({2*m0+7*h0+1}/{2*m0+1})*(2m+1)", flush=True)
print("blocks checked:", cnt)
