"""Task (4) check: inserting ONE new label into a growth placement and hanging a new leaf from it.
For every growth placement on n vertices, every cut q (new label q, old labels >= q shift up by one)
and every existing vertex y as the new leaf's parent: is the result a growth placement on n+1?
Claim tested: it is one only if the old brackets that do NOT jump the new label are exactly the ones
born after the new leaf, i.e. no older bracket owes (has a debt to) the new label (README Lemma 8),
and every success is of that form.
Usage: python3 -B insert_check.py 9
"""
import sys
from twod import placements

def is_growth(edges, m):
    # edges: list of (a,b); growth placement on labels 0..m?
    L = sorted(edges, key=lambda e: -(e[1] - e[0]))
    if sorted(e[1] - e[0] for e in L) != list(range(1, m + 1)): return False
    used = {L[0][0], L[0][1]}
    if L[0] != (0, m): return False
    for a, b in L[1:]:
        if (a in used) == (b in used): return False
        used |= {a, b}
    return True

def main(n):
    m = n - 1
    tried = ok = ok_debtfree = debtfree_cuts = 0
    for P in placements(n):
        E = [(a, b) for a, b, _ in P]
        for q in range(0, m + 2):
            sh = lambda v: v + 1 if v >= q else v
            E2 = [(sh(a), sh(b)) for a, b in E]
            for y in range(0, m + 2):
                if y == q: continue
                tried += 1
                new = (min(q, y), max(q, y))
                if is_growth(E2 + [new], m + 1):
                    ok += 1
                    j = new[1] - new[0]
                    # old brackets longer than j must all jump q; shorter ones must not
                    jump = lambda e: e[0] < q < e[1]
                    if all(jump(e) == (e[1] - e[0] > j) for e in E2):
                        ok_debtfree += 1
    print(f"n={n}: (placement, cut, parent) tried={tried}; growth placements produced={ok}; "
          f"of which the new label is owed by no older bracket and jumped by no younger one: {ok_debtfree}")

if __name__ == "__main__":
    for a in sys.argv[1:]: main(int(a))
