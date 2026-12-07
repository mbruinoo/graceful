#!/usr/bin/env python3
"""Show a stored block from results.json as a rail: each label m+1..m+N with its role.
Usage: show.py m a b [c]"""
import sys, json
sys.dont_write_bytecode = True
m, a, b = map(int, sys.argv[1:4]); c = int(sys.argv[4]) if len(sys.argv) > 4 else 0
legs = json.load(open("results.json"))[f"{m},{a},{b},{c}"]
legs = sorted(legs, key=lambda l: -l[0])
role = {}
for li, l in enumerate(legs):
    for j, x in enumerate(l): role[x] = f"{'abcdefghijklmnopqrstuvwxyz'[li]}{j+1}"
N = sum(len(l) for l in legs)
print(" ".join(role[x] for x in range(m + 1, m + N + 1)))
for l in legs:
    lens = [l[0]] + [abs(l[i] - l[i-1]) for i in range(1, len(l))]
    print(l, "lens", lens)
