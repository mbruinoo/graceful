<!-- Helper hand-back, 5 Dec 2026, saved verbatim by the coordinator. Not refereed. -->

## S(3,2,M): how three stems are built

I found one rule that works for every M ≥ 2 (Rule U), a second rule that works for every even M and keeps the unused labels in one run (Rule E), and an argument that the natural opening works only at M = 3. All three arguments are written out below. None has been refereed, so none is "Proved" in the CLAUDE.md sense yet.

**REPORT.md was not written.** The tool refused it because subagents may not write report files, so the full report is this message. The code is in `/home/user/graceful/src/attack2/explore/k3/`. Nothing was committed.

Files:
- `s32search.cpp`: the full search.
- `check_rules.py`: the independent checker.
- `brute_m1.py`: brute force over all labellings for M = 1.
- `classify.py`, `analyze.py`, `openings.py`: the opening tables.
- `tprime.py`, `twohub.py`: the natural-opening failure.
- `sol1..8.txt`: run output, which should not be committed.

To rerun:
```
g++ -O2 -o s32search s32search.cpp
for M in 1 2 3 4 5 6 7 8; do ./s32search $M 1 | grep '^c=' > sol$M.txt; done
python3 analyze.py; python3 openings.py; python3 check_rules.py 200
```

### 1. Counts
Growth placements of S(3,2,M), counted up to tree automorphism. Mirror pairs are both counted.

| M | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| total | 8 | 22 | 108 | 154 | 644 | 1470 | 4110 | 14816 | 49324 | 158244 | 620460 |

M = 11 took 66 s.

How I checked the search:
- Every printed solution for M ≤ 8 passes the independent checker.
- No solution is printed twice, and the set is closed under the mirror for M ≤ 10.
- For M = 1 it agrees with brute force over all 10! labellings (48 labelled = 8 up to automorphism).

Fewest runs of unused labels (from the search, M ≤ 8), which agrees with README §11:
- even M = 2, 4, 6, 8: 1 run, from exactly one mirror pair each;
- odd M = 3, 5, 7: 3 runs;
- M = 1: 2 runs.

### 2. Openings
Which vertex sits at 0 and which at m; each column also counts its mirror. No other pairing occurs.

| M | centre@0, mid@m | hub@0, its mid@m | hub@0, leaf@m |
|---|---|---|---|
| 1 | 4 | 0 | 0 |
| 2 | 6 | 0 | 5 |
| 3 | 28 | 14 | 12 |
| 4 | 40 | 4 | 33 |
| 5 | 159 | 97 | 66 |
| 6 | 406 | 46 | 283 |
| 7 | 1533 | 162 | 360 |
| 8 | 5332 | 328 | 1748 |
| 9 | 20048 | 1252 | 3362 |
| 10 | 74032 | 372 | 4718 |
| 11 | 281266 | 4826 | 24138 |

Finer detail (M ≤ 10):
- **Centre at 0, a mid at m.** The other two mids are almost always at m−1 and m−3 (73657 of 74032 at M = 10).
  - For even M, the pairs {m−1, m−2} and {m−1, m−4} never occur. For odd M they do.
- **Hub at 0, its mid at m.** The centre is at 1 or 2.
- **Hub at 0, a leaf at m.** The centre is at 1 or 2. Call j the number of the hub's leaves placed on the top labels first.
  - j = M (unit 1's natural opening) occurs only at M = 3, with one solution.
  - j = M−1 occurs for every M from 3 to 10, for both parities. At even M this includes Rule E below.

**Parity lemma.** This is a standard count in the spirit of Rosa's condition; I did not check the exact citation.
- Statement: in any graceful labelling of a tree, the labels of the even-degree vertices sum to an even number.
- Why: |u−v| ≡ u+v (mod 2), and both the lengths and the labels sum to m(m+1)/2. So Σ_v (deg v − 1)·f(v) is even.
- For S(3,2,M), when M is even: the three mid labels sum to an even number.
  - This explains the gaps above: with mids at m (even) and m−1, the third mid must be odd.
- When M is odd: the mid and hub labels together sum to an even number.

### 3. Formulas (m = 3M+6)

**Rule U, every M ≥ 2, both parities.**
- Centre at 0.
- Stem A: mid m, hub 2, leaves {6, 8, …, 2M+2} and m−4.
- Stem B: mid m−1, hub 3, leaves 1, {2M+4, …, 3M+1} and m−2.
- Stem C: mid m−3, hub 4, leaves {5, 7, …, 2M+3}.

In the bracket picture, the hubs sit on cells 2, 3, 4. Hubs 4 and 2 deal the cells 5..2M+3 alternately (odd cells to hub 4, even cells to hub 2). Hub 3 takes cell 1 and the block just under the mids.

Example, M = 4: centre 0 | mid 18, hub 2: 6 8 10 14 | mid 17, hub 3: 1 12 13 16 | mid 15, hub 4: 5 7 9 11.

- Checked by `check_rules.py` for M = 2..200: tree shape, labels a bijection onto 0..m, lengths 1..m, and growth order. The unused labels never form more than 3 runs.
- It fails at M = 1, because stem B would need −1 block leaves.
- Observation (M = 2..10, not explained): this opening class contains exactly C(2M−3, M−2) placements. Swapping the hubs of the mids at m−1 and m−3 gives exactly twice that.

**Rule E, every even M ≥ 2, one run throughout.** Let x = M/2 + 2.
- Centre at 1.
- Stem X: mid m−M+1, hub 0, leaves {m−M+2, …, m} and x.
- Stem Y: mid m−M, hub M+4, leaves {3, …, M+3} except x.
- Stem Z: mid m−M−1, hub 2, leaves {M+5, …, m−M−2}.

This is unit 1's natural opening with one leaf of the hub at 0 moved from the top to the middle cell x.

Example, M = 4: centre 1 | mid 15, hub 0: 4 16 17 18 | mid 14, hub 8: 3 5 6 7 | mid 13, hub 2: 9 10 11 12.

- For M = 2..8 it is the only one-run placement up to mirror (search).
- Checked for every even M = 2..200; the unused labels always form one run.

### 4. Arguments

**Rule U: complete, all M ≥ 2.**
1. *Every label is used once.* Labels 0..4 are the centre, B's leaf at 1 and the three hubs. Labels 5..2M+3 are C's leaves (odd) and A's leaves (even). Labels 2M+4..3M+1 are B's block. Then 3M+2 is A's leaf, 3M+3 is mid C, 3M+4 is B's leaf, and 3M+5, 3M+6 are mids B and A. Each hub has M leaves.
2. *The eight long edges.* In order: length m joins centre 0 and mid m; m−1, centre and mid m−1; m−2, mid m and hub 2; m−3, centre and mid m−3; m−4, mid m−1 and hub 3; m−5, hub 3 and leaf m−2; m−6, hub 2 and leaf m−4; m−7, mid m−3 and hub 4. Each brings in a new vertex next to one already met.
3. *The leaf lengths.* Hub 4's leaves give 1, 3, …, 2M−1. Hub 2's leaves give 4, 6, …, 2M. Hub 3 gives 2 (to label 1) and 2M+1..3M−2. Together these are exactly 1..3M−2 = 1..m−8, each once.
4. *Growth order.* By length m−8 all three hubs are met, so every remaining edge adds a new leaf to a met hub. ∎

**Rule E: complete, all even M ≥ 2.** The lengths come in this order:
1. m down to m−M+2: hub 0 to its top leaves.
2. m−M+1: hub 0 to mid X.
3. m−M: mid X to the centre at 1.
4. m−M−1 and m−M−2: the centre to mids Y and Z.
5. 2M+3: mid Z to hub 2.
6. 2M+2 down to M+3: hub 2 to Z's leaves, from the top down.
7. M+2: mid Y to hub M+4.
8. M+1 down to 1: hub M+4 to the cell M+4−length, except at length x, where hub 0 reaches cell x.

- Hub M+4 skips exactly one cell, x, whose length would have been M+4−x. Hub 0 supplies length x instead, which needs x = M+4−x, so x = (M+4)/2. That is a label only when **M is even**; this is where the parity enters.
- The free cells stay one interval at every step. ∎
- For odd M, the claim "needs three runs" is only an Observation (M ≤ 7 here, M ≤ 8 in README). I found no argument for it.

Consequence (argument written, not refereed): every S(3,2,M) with M ≥ 2 has a growth placement, and M = 1 has 8. Graceful labellings of these diameter-6 lobsters may already be in the literature; I did not check. The growth-order version is not found in this repo and not checked against the literature.

### 5. Why the natural opening fails (argument written; it works only at M = 3)

**Setup.** The natural opening puts a hub at 0, its M leaves on top, its mid at m−M and the centre at 1. The next mid P is then forced to m−M−1. Shift labels down by 1 and set t = 2M+4. What remains is a sub-puzzle:
- Tree: h1 – P – c – y – h2, with M leaves on each of h1 and h2.
- Fixed: c = 0 and P = t.
- Free cells: 1..t−1, using lengths t−1 down to 1.

**Case h1 = 1.**
- h1 places j ≤ M leaves on top, then y lands at t−2−j.
- At the next length every target is used or lies beyond the top free cell y+1. Dead.

**Case y = t−1.**
- If h1 = 2 next, it is dead at the following length.
- So h2 = 1. Then h2 places k leaves on top, with k ≤ M−1 (k = M collides), and h1 lands at k+3.

**End game.** All hubs are now met, so order no longer matters.
- The hubs are at 1 and q = k+3; write d = k+2. There are d−1 cells between the hubs and s = 2M−1−2k cells to the right.
- **Peeling:** while s ≥ d, the lengths s+1..s+d−1 are forced onto hub 1 at cells s+2..s+d. The top cell is forced onto q with length s. Then s drops to s−d.
- If s = d−1, the forced cells hit q. Dead.
- If 1 ≤ s ≤ d−2, length d cannot be made. Dead.
- So d must divide 2M+3. Write 2M+3 = d·e with e ≥ 3.
- **Count:** h1 gets at most (e−2) + (d−1) leaves, but needs M. This gives (d−2)(e−2) ≤ 1, so d = e = 3 and **M = 3**. ∎

Cross-checks:
- `tprime.py`: the whole sub-puzzle has no solution for M = 1, 2, 4, 5, 6 and one for M = 3.
- `twohub.py`: the end game (ignoring leaf counts) is solvable exactly when (k+2) divides 2M+3 with quotient ≥ 3, for all M ≤ 13. It is solvable with the counts only at M = 3, k = 1.
- `s32search`: the natural opening appears only at M = 3, for M ≤ 10.

### Open
- Explain the count C(2M−3, M−2) in Rule U's opening class.
- Prove that odd M needs three runs.
- Try Rule U's shape for K ≥ 4 stems: hubs on cells 2..K+1 with the mids on top.
