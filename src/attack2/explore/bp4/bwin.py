# bwin.py: pin the two shuffle blocks (blocks.py) except for a window set of slots, let CP-SAT
# (free.py model: B = B0, free pairing) fill the rest.
import sys, json, time
from blocks import even_block, odd_block
from free import solve
from view import show as vshow


def pins(k, layout, free_fn):
    N = 4 * k + 2
    if layout == "OE": O = odd_block(7, k); E = even_block(2 * k + 5, k)
    elif layout == "EO": E = even_block(7, k); O = odd_block(2 * k + 5, k)
    elif layout == "OE9": O = odd_block(9, k); E = even_block(2 * k + 7, k)
    else: raise ValueError
    fix = []
    for name, B in (("O", O), ("E", E)):
        for p, (b, l, t) in enumerate(B):
            if not free_fn(name, p, b, t, k): fix.append((b, l, t))
    return fix


def mkfree(w, small=6, mid=True):
    def f(name, p, b, t, k):
        m = k - 1; n = m // 2
        if p < w or p >= m - w: return True
        if mid and abs(p - n) < w: return True
        if abs(t) <= small or abs(t) >= k - 1: return True
        return False
    return f


if __name__ == "__main__":
    layout = sys.argv[1]; w = int(sys.argv[2]); small = int(sys.argv[3]); secs = float(sys.argv[4])
    for J in [int(a) for a in sys.argv[5].split(",")]:
        k = (J - 1) // 2
        fix = pins(k, layout, mkfree(w, small))
        r, dt = solve(J, secs, fix=fix, G=2 * J)
        print(J, layout, w, small, len(fix), r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
        if not isinstance(r, str):
            fs = set(fix)
            for b, l, t in r[0]:
                if (b, l, t) not in fs: print("   free:", (b, l, t), "->", (b + t, l + t))
            print("   Q", r[1])
            json.dump(dict(J=J, prs=r[0], Q=r[1]), open(f"bwin_{layout}_{J}.json", "w"))
