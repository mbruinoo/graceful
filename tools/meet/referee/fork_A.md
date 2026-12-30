# Referee A: "Three longest edges: Fails" (fork family, src/zeronode/WRITEUP.md, Round 2)

**Verdict: stands.** No repair needed. Model: Sonnet (a short check).

## Steps attacked
- **Family.** n = 2L+5; non-leaf nodes c, the L nodes p, a, b: L+3. Holds.
- **Choice.** b = 0, a = N gives length N; x = N-1 gives N-1 (at the end numbered 0, as the definition asks); y = N-2 gives N-2. Numbers distinct, lengths distinct, a-b joins two non-leaf nodes. Legitimate.
- **What is left.** Numbers 1..N-3 for c and the 2L leg nodes (2L+1 = N-3 of them); lengths 1..N-3 for a-c, the c-p edges and the p-q edges.
- **Length N-3.** Inside 1..N-3 differences are at most N-4, so it is a-c and c = 3. Holds.
- **Length N-4.** A c-p edge has length at most max(N-6, 2) = N-6 for N >= 8 (L >= 2). So it is a p-q edge, and must be {1, N-3}.
- **Length N-5.** N-5 > max(N-6, 2) when N >= 8, so again a p-q edge, {1, N-4} or {2, N-3}. It has a different length, so it is on a different leg, yet it shares a number with {1, N-3}. Contradiction.
- **L = 2, 3** (N = 8, 10): every inequality above holds. At L = 2, N-5 = 3 and c-p edges reach only 2.
- **L = 1** (N = 6): the step for N-4 = 2 fails, since a c-p edge can have length 2. Labelling: c=3, a=6, b=0, x=5, y=4, p=1, q=2.
- **Parity.** It bites only if all the odd-degree nodes, or all the even-degree nodes, are already numbered. The q are odd-degree and free; the p are even-degree and free. So it forbids nothing, for every L.

## What I ran (own programs; fork_family.py not read)
In /tmp/claude-0/s/074123118019/scratchpad:
- `f.py`, complete backtracking (lengths placed from largest down): no labelling for L = 2..12 (n = 9..29); found one for L = 1. With y left free (two edges fixed): labellings exist for L = 1..7.
- `p.py`, all permutations of 1..N-3: 1 labelling at L = 1, 0 at L = 2 and 3; neither degree-parity class is fully fixed.

Not refereed: the other claims of Round 2 (the tables, the all-inner version, the two-edge Conjecture).
