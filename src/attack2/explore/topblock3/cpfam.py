"""Explicit solutions of CP(h,s) (see unified.py for the definition).
  rot(h)      s = 0     perfect rotation
  ident(h,s)  s = h, h+1   identity
  bq(h,s)     boustrophedon family (boust.py): all s >= h-1 and a sparse set below
  s1(h)       s = 1     five translation pieces
  s2(h)       s = 2     seven translation pieces (h >= 12)
Pieces are (first, last, shift): sigma(i) = i + shift for first <= i <= last."""
from boust import bq
from frame import cp_target, is_cp

def from_pieces(pcs):
    sig = {}
    for a, b, d in pcs:
        for i in range(a, b+1): sig[i] = i + d
    return sig

def rot(h):
    n = 2*h + 1
    return from_pieces([(1, h, h+1), (h+1, n, -h)])

def ident(h, s):
    assert s in (h, h+1)
    return {i: i for i in range(1, 2*h+2-s)}

def s1(h):
    if h % 2 == 0:
        p = h // 2
        return from_pieces([(1, p, h), (p+1, p+1, -1), (p+2, 2*p+1, h-1), (2*p+2, 3*p, -(h+1)), (3*p+1, 4*p, -h)])
    p = (h - 1) // 2
    return from_pieces([(1, p, h), (p+1, p+1, 0), (p+2, 2*p+2, h-1), (2*p+3, 3*p+2, -(h+1)), (3*p+3, 4*p+2, -h)])

def s2(h):
    if h % 2 == 0:
        p = h // 2
        return from_pieces([(1, p-2, h+1), (p-1, p-1, 3), (p, p+1, 0), (p+2, 2*p+1, h-2),
                            (2*p+2, 2*p+2, -1), (2*p+3, 3*p+1, -(h+2)), (3*p+2, 4*p-1, -(h-1))])
    p = (h - 1) // 2
    return from_pieces([(1, p, h+3), (p+1, p+3, -1), (p+4, p+5, -6), (p+6, 2*p+2, h-2),
                        (2*p+3, 2*p+5, -1), (2*p+6, 3*p+2, -(h+4)), (3*p+3, 4*p+1, -(h-1))])

def explicit(h, s):
    """an explicit solution of CP(h,s) if one of the families covers it, else None"""
    if s == 0: return rot(h)
    if s in (h, h+1): return ident(h, s)
    cand = []
    if s == 1: cand.append(s1(h))
    if s == 2 and h >= 4: cand.append(s2(h))
    b = bq(h, s)
    if b is not None: cand.append(b)
    for c in cand:
        try:
            if is_cp(h, s, c): return c
        except Exception: pass
    return None

if __name__ == "__main__":
    import sys
    H = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for name, fam, srange in [("rot", lambda h, s: rot(h), lambda h: [0]),
                              ("ident", ident, lambda h: [h, h+1]),
                              ("s1", lambda h, s: s1(h), lambda h: [1]),
                              ("s2", lambda h, s: s2(h), lambda h: [2])]:
        bad = []
        for h in range(1, H+1):
            for s in srange(h):
                if s > h+1: continue
                try: ok = is_cp(h, s, fam(h, s))
                except Exception: ok = False
                if not ok: bad.append(h)
        print(name, "fails for h =", bad[:20], "..." if len(bad) > 20 else "", f"(checked h <= {H})")
    cnt = sum(1 for h in range(1, H+1) for s in range(h+2) if bq(h, s) is not None and is_cp(h, s, bq(h, s)))
    print("bq: valid instances", cnt, "; covers every s >= h-1:", all(bq(h, s) is not None for h in range(1, H+1) for s in range(max(0, h-1), h+2)))
