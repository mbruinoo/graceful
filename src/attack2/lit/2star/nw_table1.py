"""Independent count of ordered graceful labellings of the 2-star with the centre at the lowest label, in the
bipartition form of Nowakowski--Whitehead (2001), Lemma 4, and comparison with their Table 1 and their m = 9 total.

1-based labels as in the paper: centre r = 1, L*_V = {2..2m+1} split into A (inner, f(u_i)) and B (outer, f(v_i)),
|A| = |B| = m, sum(B) = 2m(m+2)/3 (P1, P2). A labelling (up to permuting legs) = a bijection A -> B, a -> b, such that
the differences a - b are exactly {b - 1 : b in B}.  Counted per bipartition.

Usage: python3 nw_table1.py mmax
"""
import itertools, sys

TABLE1 = {  # m: {B: number of solutions}, typed from the paper's Table 1
    1: {(2,): 1},
    3: {(2, 3, 5): 2},
    4: {(2, 3, 5, 6): 2, (2, 3, 4, 7): 2},
    6: {(2, 4, 5, 6, 7, 8): 6, (2, 3, 5, 6, 7, 9): 4, (2, 3, 4, 6, 8, 9): 4, (2, 3, 4, 6, 7, 10): 10,
        (2, 3, 4, 5, 8, 10): 4, (2, 3, 4, 5, 7, 11): 4},
    7: {(2, 4, 5, 6, 7, 8, 10): 10, (2, 3, 5, 6, 7, 9, 10): 8, (2, 3, 4, 6, 8, 9, 10): 4, (2, 3, 5, 6, 7, 8, 11): 4,
        (2, 3, 4, 6, 7, 9, 11): 4, (2, 3, 4, 5, 8, 9, 11): 4, (2, 3, 4, 5, 7, 10, 11): 4, (2, 3, 4, 6, 7, 8, 12): 10,
        (2, 3, 4, 5, 7, 9, 12): 12, (2, 3, 4, 5, 6, 10, 12): 8, (2, 3, 4, 5, 7, 8, 13): 4, (2, 3, 4, 5, 6, 9, 13): 4},
}


def count_pairings(A, B):
    need = {b - 1 for b in B}
    A = sorted(A, reverse=True)
    cnt = 0
    def rec(i, usedB, usedD):
        nonlocal cnt
        if i == len(A):
            cnt += 1; return
        a = A[i]
        for b in B:
            if b in usedB: continue
            d = a - b
            if d in need and d not in usedD:
                usedB.add(b); usedD.add(d); rec(i + 1, usedB, usedD); usedB.discard(b); usedD.discard(d)
    rec(0, set(), set())
    return cnt


def main():
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    for m in range(1, mmax + 1):
        if (2 * m * (m + 2)) % 3:
            print(f"m={m}: 2m(m+2)/3 not an integer -> no ogl with f(r)=1 (NW Lemma 1(iii))"); continue
        target = 2 * m * (m + 2) // 3
        res = {}
        for B in itertools.combinations(range(2, 2 * m + 2), m):
            if sum(B) != target: continue
            A = [x for x in range(2, 2 * m + 2) if x not in B]
            c = count_pairings(A, B)
            if c: res[B] = c
        tot = sum(res.values())
        line = f"m={m}: bipartitions with a solution {len(res)}, total labellings {tot}"
        if m in TABLE1:
            same = res == TABLE1[m]
            line += f"; Table 1 lists {len(TABLE1[m])} bipartitions, total {sum(TABLE1[m].values())}; identical: {same}"
            if not same:
                for B in sorted(set(res) | set(TABLE1[m])):
                    if res.get(B) != TABLE1[m].get(B): line += f"\n   B={B}: here {res.get(B, 0)}, paper {TABLE1[m].get(B, 0)}"
        if m == 9:
            line += "; paper (Section 2): 'a total of 1044 solutions for the case when m = 9'"
        print(line, flush=True)


if __name__ == "__main__":
    main()
