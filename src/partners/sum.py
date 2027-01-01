#!/usr/bin/env python3
"""Summarise partners output: per n, k(T) = least over leaves of k; worst and spread over trees."""
import sys, collections
best = {}; skipped = collections.Counter()
for l in open(sys.argv[1]):
    f = l.split()
    if f[3] == "skip": skipped[int(f[1])] += 1; continue
    i, n, met, k, near, NT, left, ex = f
    key = (int(n), int(i) // 100); k = int(k)
    v = (99 if k < 0 else k, int(near) if k >= 0 else 99, int(ex), int(NT), int(left))
    if key not in best or v[:2] < best[key][:2]: best[key] = v
for n in sorted({a for a, _ in best}):
    rows = {t: v for (a, t), v in best.items() if a == n}
    ks = collections.Counter(v[0] for v in rows.values())
    worst = max(ks); w = [t for t, v in rows.items() if v[0] == worst]
    print(f"n={n} trees={len(rows)} max k(T)={worst} spread={dict(sorted(ks.items()))} "
          f"max nearest={max(v[1] for v in rows.values())} inexact={sum(not v[2] for v in rows.values())} worst_trees={w[:5]}")
print("jobs skipped (too many labellings):", dict(skipped))
