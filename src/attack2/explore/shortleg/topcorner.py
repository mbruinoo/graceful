#!/usr/bin/env python3
"""Top-corner check for m=1, k=3 (Lemma T2 in the report).
Rank picture: rows R=1,2,.. are the lowest labels (valleys near the top corner), columns C=1,2,.. the highest labels
(C=1 is label N+1).  An edge between row R and column C has length N+1-(R+C) ('depth' R+C); a first edge x1 at column C
has length N+2-C (depth C-1).  Lengths are dealt from the top: depth 0,1,2,...  Each depth is either a new x1 (3 legs in
all, one of them S) or extends the head of a started leg A/B (col -> a free row R=d-C, row -> a free column C=d-R; rows
increase and columns increase along a leg).  Leg S is frozen after its x1: its first cell (x2's row) lies deeper than
anything dealt.  A row or column that no head can reach any more ('dead') is forbidden: rows/columns other than S's are
owned by A or B, and S owns no further column and its row is deeper than the horizon.
Prints the largest T such that depths 0..T can all be covered."""
import sys
sys.dont_write_bytecode = True
CAP = int(sys.argv[1]) if len(sys.argv) > 1 else 30
best = [-1, None]
def rec(d, heads, S_col, rows, cols, hist):
    # heads: list of [kind, lastrow, lastcol]; kind 'c' at column (needs a row next), 'r' at row (needs a column)
    if heads or S_col:
        fr = min([h[1] for h in heads], default=10**9); fc = min([h[2] for h in heads], default=10**9)
        if len(heads) + (S_col is not None) == 3:
            for r in range(1, min(fr, d)):
                if r not in rows: return            # dead row
            for c in range(1, min(fc, d + 1)):
                if c not in cols: return            # dead column
    if d - 1 > best[0]: best[0] = d - 1; best[1] = hist
    if d > CAP: return
    n = len(heads) + (S_col is not None)
    C = d + 1
    if C not in cols and n < 3:
        if S_col is None and C <= 4:
            rec(d + 1, heads, C, rows, cols | {C}, hist + [(d, 'S.x1', C)])
        rec(d + 1, heads + [('c', 0, C)], S_col, rows, cols | {C}, hist + [(d, 'x1', C)])
    for i, (kind, lr, lc) in enumerate(heads):
        if kind == 'c':
            R = d - lc
            if R > lr and R not in rows:
                rec(d + 1, heads[:i] + [('r', R, lc)] + heads[i+1:], S_col, rows | {R}, cols, hist + [(d, 'cell', R, lc)])
        else:
            C2 = d - lr
            if C2 > lc and C2 not in cols:
                rec(d + 1, heads[:i] + [('c', lr, C2)] + heads[i+1:], S_col, rows, cols | {C2}, hist + [(d, 'cell', lr, C2)])
rec(0, [], None, frozenset(), frozenset(), [])
T, hist = best
print('top corner: with S frozen after its x1, depths 0..%d (lengths N+1 down to N+1-%d) can be covered by A, B' % (T, T))
print('a longest witness:', hist)
