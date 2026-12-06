# Referee LL: Lemma B (zigzag), item 3 (B0 forces start), DCC pairing tiling, for all hooked J <= JMAX.
import sys
from check_certs import family_top, own_dcc

def hooked(J): return (J % 4 == 3 and J >= 7) or (J % 4 == 2 and J >= 10)

def B0(J): return sorted({1, 3, 6} | set(range(7, 2 * J, 2)))

def zigzag(J):
    mp = {}
    if J % 2 == 1:
        k = (J - 1) // 2
        mp[1] = (1, 0); mp[3] = (2, 1); mp[6] = (4, 2)
        for m in range(1, k): mp[4*m+3] = (2*m+1, 2*m+2)
        for m in range(2, k + 1): mp[4*m+1] = (2*m+2, 2*m-1)
    else:
        k = J // 2
        mp[1] = (1, 0); mp[3] = (2, 1); mp[6] = (3, 3)
        for m in range(1, k): mp[4*m+3] = (2*m+3, 2*m)
        for m in range(2, k): mp[4*m+1] = (2*m, 2*m+1)
    return mp

def scan_dcc(J):
    """Independent re-implementation of the scan rule described in REPORT item 4."""
    pat = "DCC"; i = 2; prs = [(1, 2)]; open_ = [6]
    for x in range(7, 2 * J + 1):
        if x == 2 * J - 1: continue
        if x % 2: open_.append(x); continue
        d = pat[i % 3]; i += 1
        if len(open_) == 1: d = "D"
        prs.append((open_.pop(-1 if d == "D" else 0), x))
    assert not open_
    return sorted(prs)

def item3(J):
    """Brute force: all ways to give 2,4,5 a part whose minimum is in B0, sizes allowed by (I):
    part of 1 and part of 3, sizes in {2,3} (size 1 = Q impossible since they get leaves),
    check: only (1,2) and {3,4,5} survive the constraints 'size-3 part has t=0 and x+0 in M for all x'."""
    Mset = {0} | set(range(2, 2 * J + 1))
    B = set(B0(J)); res = []
    for o2 in [b for b in B if b < 2]:
        for o4 in [b for b in B if b < 4]:
            for o5 in [b for b in B if b < 5]:
                parts = {}
                for x, o in ((2, o2), (4, o4), (5, o5)): parts.setdefault(o, {o}).add(x)
                ok = all(len(p) <= 3 for p in parts.values())
                # a 3-cell part has shift 0: every cell must lie in M
                ok = ok and all(all(x in Mset for x in p) for p in parts.values() if len(p) == 3)
                if ok: res.append(sorted(tuple(sorted(p)) for p in parts.values()))
    return res

if __name__ == "__main__":
    JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    n = 0; bad = []; endres = {}
    for J in range(5, JMAX + 1):
        if not hooked(J): continue
        n += 1
        b0 = B0(J); mp = zigzag(J)
        Sp = list(range(1, J)) + [J + 1]
        if len(b0) != J: bad.append((J, "B0 size"))
        if sorted(mp) != b0: bad.append((J, "zig domain"))
        if sorted(s for s, w in mp.values()) != Sp: bad.append((J, "s-values"))
        if sorted(w for s, w in mp.values()) != list(range(J)): bad.append((J, "w-values"))
        if any(s + w != b for b, (s, w) in mp.items()): bad.append((J, "s+w"))
        if sum(b0) != J * J + 1: bad.append((J, "sum"))
        # DCC
        prs, left = own_dcc(J)
        if prs and sorted(prs) + ([tuple(left)] if left else []) != sorted(prs + ([tuple(left)] if left else [])): pass
        full = sorted(prs + ([tuple(left)] if len(left) == 2 else []))
        if len(left) not in (0, 2): bad.append((J, f"leftover {left}"))
        if (len(left) == 2) != (J % 6 in (2, 5)): bad.append((J, f"irregular residue {left}"))
        if len(left) == 2:
            endres.setdefault(J % 6, set()).add((left[0] - 2 * J, left[1] - 2 * J))
        if full != scan_dcc(J): bad.append((J, "scan mismatch"))
        cells = sorted([x for p in full for x in p] + [3, 4, 5, 2 * J - 1])
        if cells != list(range(1, 2 * J + 1)): bad.append((J, "tiling"))
        if any(not a < b for a, b in full): bad.append((J, "order"))
        if sorted([a for a, b in full] + [3, 2 * J - 1]) != b0: bad.append((J, "minima != B0"))
        e = family_top(J); T = sorted(h - J for h in e)
        if len(full) != J - 2 or 0 not in T or 1 not in T or len(T) != J: bad.append((J, "counts"))
        Mset = {0} | set(range(2, 2 * J + 1))
        if sorted(Mset - {3, 4, 5, 2 * J}) != [0, 2] + list(range(6, 2 * J)): bad.append((J, "target"))
        r3 = item3(J)
        if r3 != [[(1, 2), (3, 4, 5)]]: bad.append((J, f"item3 {r3}"))
    print("hooked J checked:", n, "up to", JMAX)
    print("end pair offsets (relative to 2J) by J mod 6:", endres)
    print("failures:", bad if bad else "none")
