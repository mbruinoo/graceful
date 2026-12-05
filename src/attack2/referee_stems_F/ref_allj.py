"""Referee F: independent check of allJ/REPORT.md (hub-set rule, four families).

Written from the report's tables only. Usage:
  python3 ref_allj.py pairs JMAX        # pairing conditions for J = 4..JMAX (J != 6)
  python3 ref_allj.py trees JMAX MMAX   # full trees, definition-level checks
  python3 ref_allj.py rule JMAX         # brute-force the rule's hypotheses (small J)
"""
import sys
from itertools import permutations


# ---------- families: return (H, e, leaves) with leaves: hub -> list of first leaves ----------

def fam_1mod4(J):
    assert J % 4 == 1 and J >= 5
    s = (J - 1) // 4; k = 2 * s
    e, L = {}, {}
    for i in range(1, k + 2):
        e[J - 1 + i] = J - 1 + 2 * i
    for i in range(k + 2, J + 1):
        e[i - 1] = 2 * i - 1
    for j in range(1, s + 1): L[k + j] = [k + 1 - j]                 # A
    L[k + s + 1] = [4 * k + 2 - s]                                     # B
    for j in range(1, s + 1): L[k + s + 1 + j] = [s + 1 - j]           # C
    L[2 * k + 2] = [3 * k + 2]                                         # D
    for j in range(1, s + 1): L[2 * k + 2 + j] = [4 * k + 3 - j]       # E
    for j in range(1, s): L[2 * k + 2 + s + j] = [3 * k + 2 + s - j]   # F
    H = set(range(k + 1, 3 * k + 2))
    return H, e, L


def fam_0mod4(J):
    assert J % 4 == 0 and J >= 4
    s = J // 4; k = 2 * s
    e, L = {}, {}
    for h in range(k, 2 * k): e[h] = 4 * k - h
    for h in range(2 * k + 1, 3 * k + 1): e[h] = 6 * k + 1 - h
    for j in range(1, s + 1): L[k - 1 + j] = [k - j]                   # A
    L[k + s] = [3 * k + s]                                             # B
    for j in range(1, s): L[k + s + j] = [s - j]                       # C
    for j in range(1, s + 1): L[2 * k + j] = [4 * k + 1 - j]           # D
    for j in range(1, s): L[2 * k + s + j] = [3 * k + s - j]           # E
    L[3 * k] = [2 * k]                                                 # F
    H = set(range(k, 3 * k + 1)) - {2 * k}
    return H, e, L


def fam_3mod4(J):
    assert J % 4 == 3 and J >= 7
    s = (J - 3) // 4; k = 2 * s + 1
    e, L = {}, {}
    for h in range(k + 1, 2 * k + 2): e[h] = 4 * k + 3 - h
    for h in range(2 * k + 2, 3 * k + 2): e[h] = 6 * k + 4 - h
    for j in range(1, s + 2): L[k + j] = [k - j]                       # A
    L[k + s + 2] = [3 * k + s + 3]                                     # B
    for j in range(1, s): L[k + s + 2 + j] = [s - j]                   # C
    L[2 * k + 2] = [k, 4 * k + 2]                                      # D
    for j in range(1, s): L[2 * k + 2 + j] = [4 * k + 2 - j]           # E
    L[2 * k + 2 + s] = [3 * k + s + 2]                                 # F
    for j in range(1, s + 1): L[2 * k + 2 + s + j] = [3 * k + s + 2 - j]  # G
    L[2 * k + 1] = []
    H = set(range(k + 1, 3 * k + 2))
    return H, e, L


def fam_2mod4(J):
    assert J % 4 == 2 and J >= 10
    r = (J - 2) // 4; k = 2 * r + 1
    e, L = {}, {}
    e[k - 1] = 2 * k + 2
    for h in range(k + 1, k + r): e[h] = 4 * k + 2 - h
    for h in range(k + r, 2 * k - 1): e[h] = 4 * k + 1 - h
    e[2 * k] = 2 * k + 1
    for h in range(2 * k + 1, 2 * k + r): e[h] = 6 * k + 1 - h
    e[2 * k + r] = 2 * k + r + 3
    for h in range(2 * k + r + 1, 3 * k + 1): e[h] = 6 * k + 2 - h
    L[k - 1] = [k - 2]
    for j in range(1, r): L[k + j] = [k - 2 - j]
    L[k + r] = [3 * k + r]
    for j in range(1, r): L[k + r + j] = [r - j]
    L[2 * k + 1] = [2 * k - 1, 4 * k - 1]
    for j in range(1, r): L[2 * k + 1 + j] = [4 * k - 1 - j]
    for j in range(1, r): L[2 * k + r + j] = [3 * k + r - j]
    L[3 * k - 1] = [k]
    L[3 * k] = [4 * k]
    L[2 * k] = []
    H = {k - 1} | set(range(k + 1, 2 * k - 1)) | set(range(2 * k, 3 * k + 1))
    return H, e, L


def family(J):
    return {0: fam_0mod4, 1: fam_1mod4, 2: fam_2mod4, 3: fam_3mod4}[J % 4](J)


def hooked(J):
    return J % 4 in (2, 3)


# ---------- pairing conditions (Theorem A / B hypotheses) ----------

def check_pairs(J):
    H, e, L = family(J)
    errs = []
    if len(H) != J or not H <= set(range(1, 2 * J + 1)): errs.append("H size/range")
    if set(e) != H: errs.append("e domain != H (dup or missing hub)")
    if sorted(e.values()) != list(range(J + 1, 2 * J + 1)): errs.append("slots not bijection")
    if sorted(e[h] - h for h in e) != list(range(1, J + 1)): errs.append("slot diffs")
    if set(L) != H: errs.append("leaf-table hubs != H")
    leaves = [x for h in L for x in L[h]]
    if sorted(leaves) != sorted(set(range(1, 2 * J + 1)) - H): errs.append("leaves != [1,2J]-H")
    lens = sorted(abs(x - h) for h in L for x in L[h])
    if lens != list(range(1, J + 1)): errs.append("leaf lengths")
    if hooked(J):
        if not (J in H and J + 1 in H): errs.append("J,J+1 not hubs")
        if e.get(J) != J + 1 or e.get(J + 1) != 2 * J: errs.append("hook slots")
        if L.get(J) != [] or len(L.get(J + 1, [])) != 2: errs.append("hook leaf counts")
        if any(len(L[h]) != 1 for h in H - {J, J + 1}): errs.append("other leaf counts")
    else:
        if any(len(L[h]) != 1 for h in H): errs.append("leaf counts")
    return errs


# ---------- placements ----------

def placement(J, M):
    """list of stems (mid, hub, [leaves])"""
    H, e, L = family(J)
    st = []
    if not hooked(J):
        for h in H:
            st.append((J * M + e[h], h, L[h] + [e[h] + J * t for t in range(1, M)]))
    else:
        assert M >= 2
        for h in H:
            if h == J:
                st.append((J * M + J + 2, h, [J + 1 + J * t for t in range(1, M + 1)]))
            elif h == J + 1:
                st.append((J * M + J, h, L[h] + [2 * J + J * t for t in range(1, M - 1)]))
            else:
                st.append((J * M + e[h] + 1, h, L[h] + [e[h] + J * t for t in range(1, M)]))
    return st


def check_tree(J, M, st):
    m = J * (M + 2)
    edges = []
    for mid, hub, lv in st:
        if len(lv) != M: return "hub degree"
        edges.append((0, mid)); edges.append((mid, hub))
        edges += [(hub, x) for x in lv]
    if len(st) != J: return "stem count"
    labels = [0] + [v for mid, hub, lv in st for v in [mid, hub] + lv]
    if sorted(labels) != list(range(m + 1)): return "labels"
    lens = sorted(abs(a - b) for a, b in edges)
    if lens != list(range(1, m + 1)): return "lengths"
    # growth definition directly: longest first, each edge exactly one foot already used
    used = set()
    for a, b in sorted(edges, key=lambda ab: -abs(ab[0] - ab[1])):
        if not used:
            used |= {a, b}; continue
        if (a in used) == (b in used): return "growth order"
        used |= {a, b}
    # Theorem 7 criterion rooted at 0
    for mid, hub, lv in st:
        if not (mid > mid - hub > max(abs(hub - x) for x in lv)): return "decrease"
    return None


# ---------- brute force over rule hypotheses (small J): does Theorem A/B ever fail? ----------

def rule_instances(J, hookedrule, cap=200):
    """enumerate up to cap solutions (H,e,f) of the rule hypotheses by backtracking"""
    out = []
    N = 2 * J
    # slot pairing: assign d=J..1 to hubs
    def slots(d, usedh, useds, e):
        if len(out) >= cap: return
        if d == 0:
            leaves(dict(e)); return
        for h in range(1, N + 1):
            s = h + d
            if J + 1 <= s <= N and h not in usedh and s not in useds:
                if hookedrule and ((h == J) != (d == 1) or (h == J + 1) != (d == J - 1)): continue
                e[h] = s; usedh.add(h); useds.add(s)
                slots(d - 1, usedh, useds, e)
                del e[h]; usedh.discard(h); useds.discard(s)
    def leaves(e):
        H = set(e); free = sorted(set(range(1, N + 1)) - H)
        need = {h: (0 if hookedrule and h == J else 2 if hookedrule and h == J + 1 else 1) for h in H}
        def rec(i, usedlen, f):
            if len(out) >= cap: return
            if i == len(free):
                if all(len(f.get(h, [])) == need[h] for h in H):
                    out.append((dict(e), {h: list(v) for h, v in f.items()}))
                return
            x = free[i]
            for h in H:
                l = abs(x - h)
                if l <= J and l not in usedlen and len(f.get(h, [])) < need[h]:
                    f.setdefault(h, []).append(x); usedlen.add(l)
                    rec(i + 1, usedlen, f)
                    f[h].pop(); usedlen.discard(l)
        rec(0, set(), {})
    slots(J, set(), set(), {})
    return out


def place_from(J, M, e, f, hookedrule):
    st = []
    for h in e:
        lv = f.get(h, [])
        if not hookedrule:
            st.append((J * M + e[h], h, lv + [e[h] + J * t for t in range(1, M)]))
        elif h == J:
            st.append((J * M + J + 2, h, [J + 1 + J * t for t in range(1, M + 1)]))
        elif h == J + 1:
            st.append((J * M + J, h, lv + [2 * J + J * t for t in range(1, M - 1)]))
        else:
            st.append((J * M + e[h] + 1, h, lv + [e[h] + J * t for t in range(1, M)]))
    return st


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "pairs":
        JM = int(sys.argv[2]); bad = 0
        for J in range(4, JM + 1):
            if J == 6: continue
            er = check_pairs(J)
            if er: bad += 1; print("FAIL J=%d" % J, er)
        print("pairs: J=4..%d (J!=6), failures:" % JM, bad)
    elif mode == "trees":
        JM, MM = int(sys.argv[2]), int(sys.argv[3]); n = 0
        for J in range(4, JM + 1):
            if J == 6: continue
            for M in range(2 if hooked(J) else 1, MM + 1):
                r = check_tree(J, M, placement(J, M)); n += 1
                if r: print("FAIL J=%d M=%d" % (J, M), r)
        print("trees checked:", n)
    elif mode == "rule":
        JM = int(sys.argv[2])
        for J in range(2, JM + 1):
            for hk in (False, True):
                inst = rule_instances(J, hk)
                bad = 0
                for e, f in inst:
                    for M in range(2 if hk else 1, 6):
                        if check_tree(J, M, place_from(J, M, e, f, hk)): bad += 1
                print("J=%d %s: instances=%d (cap 200), failing placements=%d"
                      % (J, "hooked" if hk else "layered", len(inst), bad))
