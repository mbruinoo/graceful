#!/usr/bin/env python3
"""Decision tree of longest-first bracket placements as a walk on states.

usage: python3 states.py MMIN MMAX [--nerode]

A green node in row k (bracket of length d = m-k just placed) carries the
partition of slots 0..m-1 into components of the forest drawn so far.
The colour word of its children (bracket d-1 at a = 0..m-d) is
  word[a] = R if a, a+d-1 are in one component, else G.
Everything below a green node depends only on its partition (the state).

Prints per row k: number of green nodes, number of distinct partitions
(states), number of distinct child words, and with --nerode the number of
Myhill-Nerode classes (green nodes with identical coloured subtrees).
Also green leaf count (tree placements) and red counts by row.
"""
import sys
from collections import defaultdict

def canon(comp):
    seen = {}; out = []
    for c in comp:
        if c not in seen: seen[c] = len(seen)
        out.append(seen[c])
    return tuple(out)

def run(m, nerode=False):
    start = list(range(m)); start[m - 1] = 0
    rows = [{canon(start): 1}]            # row 1: bracket m-1 at 0
    reds = [0]; words = [None]
    for d in range(m - 2, 0, -1):
        cur = rows[-1]; new = defaultdict(int); red = 0; ws = set()
        for P, c in cur.items():
            w = []
            for a in range(m - d):
                if P[a] == P[a + d]: w.append('R'); red += c; continue
                w.append('G')
                x, y = P[a], P[a + d]
                new[canon([x if v == y else v for v in P])] += c
            ws.add(''.join(w))
        rows.append(dict(new)); reds.append(red); words.append(ws)
    res = []
    for k, (r, rd, ws) in enumerate(zip(rows, reds, words), start=1):
        res.append(dict(k=k, green=sum(r.values()), states=len(r), red=rd,
                        words=(len(ws) if ws is not None else None)))
    if nerode:
        # bottom-up signature: sig of a green state in row k = tuple over children
        sig = {P: 0 for P in rows[-1]}       # leaves: all the same
        ids = {}
        nclass = [1]
        for k in range(len(rows) - 2, -1, -1):
            d = m - 2 - k                      # length of the children of row k+1 nodes
            new = {}; ids = {}
            for P in rows[k]:
                t = []
                for a in range(m - d):
                    if P[a] == P[a + d]: t.append(-1)
                    else:
                        x, y = P[a], P[a + d]
                        t.append(sig[canon([x if v == y else v for v in P])])
                t = tuple(t)
                new[P] = ids.setdefault(t, len(ids))
            sig = new; nclass.append(len(ids))
        nclass = nclass[::-1]
        for k, r in enumerate(res): r['nerode'] = nclass[k]
    return res, rows

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2]); ner = '--nerode' in sys.argv
    for m in range(a, b + 1):
        res, rows = run(m, ner)
        print(f'm={m} tree placements={res[-1]["green"]} reds by row={[r["red"] for r in res]}')
        for r in res:
            print('   ', ' '.join(f'{k}={v}' for k, v in r.items()))
        sys.stdout.flush()
