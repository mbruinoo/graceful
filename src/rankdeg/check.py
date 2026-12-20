"""Independent check of two statements in A. Younso, "A ranked-degree obstruction to graceful leaf insertion"
(hexagon:2612.01473v1, 12 Dec 2026), in the notebook's language: rank = slot, start of length d = a_d (the bracket vector).
 T1: for one bracket of each length 1..m on slots 0..m with slot degrees delta, b_j = sum_{i>j} (delta_i - 1), j = 0..m-1,
     is the degree sequence of the simple graph with edges (i, i+d) for i < a_d.  Checked on every bracket vector, m <= 7.
 T2 (s = 0): donor line with brackets 1-2, 2-4, 0-3, 0-4 (the notebook's stuck 5-path line), new leaf on the dot at slot 2.
     For every gap, NO bracket vector at all has the resulting slot degrees. Checked by enumerating all 5! vectors.
Usage: python3 check.py"""
from itertools import product
def degs(m, a):
    d = [0]*(m+1)
    for L in range(1, m+1): d[a[L-1]] += 1; d[a[L-1]+L] += 1
    return d
bad = tot = 0
for m in range(1, 8):
    for a in product(*[range(m-L+1) for L in range(1, m+1)]):
        dl = degs(m, a); b = [sum(x-1 for x in dl[j+1:]) for j in range(m)]
        aux = [0]*m
        for L in range(1, m+1):
            for i in range(a[L-1]): aux[i] += 1; aux[i+L] += 1
        tot += 1; bad += aux != b
print("T1: bracket vectors checked", tot, "disagreements", bad)
donor = [(1, 2), (2, 4), (0, 3), (0, 4)]; old = degs(4, [1, 2, 0, 0]); old[2] += 1   # leaf hung on slot 2
allv = {}
for a in product(*[range(5-L+1) for L in range(1, 6)]): allv.setdefault(tuple(degs(5, a)), []).append(a)
for g in range(6):
    prof = tuple(old[:g] + [1] + old[g:])
    print("T2: leaf in gap", g, "slot degrees", prof, "bracket vectors with these degrees:", len(allv.get(prof, [])))
