"""Exhaustive search for the hypotheses of the report's Lemma (M = 1 hooked rule).

usage: python3 rule_search.py J [J ...]
Counts hub sets H (with a leaf pairing and a slot pairing) for each J.
Leaf pairing = hooked Skolem sequence on L = [1,2J-1] u {2J+1} with one end of
each pair marked as hub; slot pairing found by backtracking.
"""
import sys


def hooked_skolem(J):
    L = sorted(set(range(1, 2 * J)) | {2 * J + 1})
    Ls = set(L)
    used_pos = set()
    used_d = [False] * (J + 1)
    pairs = []
    out = []

    def rec():
        x = next((p for p in L if p not in used_pos), None)
        if x is None:
            out.append(list(pairs))
            return
        for d in range(1, J + 1):
            y = x + d
            if not used_d[d] and y in Ls and y not in used_pos:
                used_d[d] = True
                used_pos.update((x, y))
                pairs.append((x, y))
                rec()
                pairs.pop()
                used_pos.difference_update((x, y))
                used_d[d] = False
    rec()
    return out


def slot_pairing(J, H):
    E = {J} | set(range(J + 2, 2 * J + 1))
    D = set(range(1, J)) | {J + 1}
    hs = sorted(H)
    usedE, usedD = set(), set()

    def rec(i):
        if i == len(hs):
            return True
        h = hs[i]
        for e in E - usedE:
            d = e - h
            if d in D and d not in usedD:
                usedE.add(e)
                usedD.add(d)
                if rec(i + 1):
                    return True
                usedE.discard(e)
                usedD.discard(d)
        return False
    return rec(0)


def main():
    for J in map(int, sys.argv[1:]):
        seqs = hooked_skolem(J)
        target = J * J - 2
        Hs = set()
        for P in seqs:
            # choose hub end of each pair with sum = target
            sols = {0: [frozenset()]}
            for a, b in P:
                ns = {}
                for s, lst in sols.items():
                    for x in (a, b):
                        ns.setdefault(s + x, []).extend(S | {x} for S in lst)
                sols = {s: v for s, v in ns.items() if s <= target}
            for H in sols.get(target, []):
                Hs.add(H)
        good = [H for H in Hs if slot_pairing(J, H)]
        print("J=%d: %d hooked Skolem sequences, %d hub sets with sum J^2-2 and a leaf pairing, %d also with a slot pairing"
              % (J, len(seqs), len(Hs), len(good)))
        if good and len(good) <= 3:
            for H in good:
                print("   H =", sorted(H))


if __name__ == "__main__":
    main()
