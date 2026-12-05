"""Can the classical sequences themselves serve as the leaf pairing of
Thm 20.6 (Skolem's, J = 0,1 mod 4) or Lemma 20.10 (O'Keefe's, J = 2,3 mod 4)?
Search: choose one end of each pair as the hub, then look for a slot bijection
e: H -> slots with differences e(h)-h taking each value of Dset once."""
import sys, itertools
from compare_classical import skolem_classical, skolem_small, okeefe

def slot_ok(H, slots, Dset):
    H = sorted(H); used_s = set(); used_d = set()
    def rec(i):
        if i == len(H): return True
        h = H[i]
        for s in slots:
            d = s - h
            if s not in used_s and d in Dset and d not in used_d:
                used_s.add(s); used_d.add(d)
                if rec(i + 1): return True
                used_s.discard(s); used_d.discard(d)
        return False
    return rec(0)

def search(P, slots, Dset, target_sum):
    P = sorted(P); n = 0
    for choice in itertools.product((0, 1), repeat=len(P)):
        H = [p[c] for p, c in zip(P, choice)]
        if sum(H) != target_sum: continue
        n += 1
        if slot_ok(H, slots, Dset): return H, n
    return None, n

def tree_check(P, H, slots, Dset, J):
    """Build the S(J,2,1) placement (centre 0, mid J+e(h), hub h, leaf = other end)
    and test it against the definition and Horton's condition at the centre."""
    from morgan import is_graceful_tree, horton_roots
    Hl = sorted(H); e = {}; us = set(); ud = set()
    def rec(i):
        if i == len(Hl): return True
        h = Hl[i]
        for s in slots:
            d = s - h
            if s not in us and d in Dset and d not in ud:
                us.add(s); ud.add(d); e[h] = s
                if rec(i + 1): return True
                us.discard(s); ud.discard(d)
        return False
    assert rec(0)
    Hs = set(H); E = set()
    for a, b in P:
        h, l = (a, b) if a in Hs else (b, a)
        E |= {frozenset((0, J + e[h])), frozenset((J + e[h], h)), frozenset((h, l))}
    roots, _ = horton_roots(E, 3 * J + 1)
    return is_graceful_tree(E, 3 * J + 1) and 0 in roots

if __name__ == '__main__':
    for J in range(4, 19):
        if J % 4 in (0, 1):
            P = skolem_classical(J) or skolem_small(J); slots = list(range(J+1, 2*J+1))
            D = set(range(1, J+1)); tgt = J*J; name = "Skolem (classical)"
        elif J >= 7:
            P = okeefe(J); slots = [J] + list(range(J+2, 2*J+1))
            D = set(range(1, J)) | {J+1}; tgt = J*J - 2; name = "hooked (O'Keefe)"
        else:
            continue
        H, n = search(P, slots, D, tgt)
        ok = tree_check(P, H, slots, D, J) if H else False
        print(f"J={J} {name}: hub choices with the forced sum {n}; rule solvable: {H is not None}; "
              f"tree is a growth placement with centre 0: {ok}", H or "")
