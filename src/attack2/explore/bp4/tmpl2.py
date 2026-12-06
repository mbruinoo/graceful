# tmpl2.py: frame + two odd mirrors (O-minus on [k+8, 2k+2] -> -1, O-plus on [2k+9, 3k+3] -> +1),
# slots with |shift - 1| or |p - end| small left free; rest solved (with optional regularity objective).
import sys, json
from frame import solve_frame
from framereg import mkobj

def mirror(a, L, off):          # off = +1 or -1
    c = 1 if off == 1 else 3
    return [(a + 2 * p, a + 2 * p + 1, L - c - 4 * p) for p in range(L // 2)]

def template(k, w):
    Q = 3 * k + 4
    frame = [(6, 8, -6), (7, k + 7, k - 5), (k + 6, Q + 1, -(k - 4))]
    Om = mirror(k + 8, k - 5, -1); Op = mirror(2 * k + 9, k - 5, +1)
    fix = []
    for B in (Om, Op):
        for p, s in enumerate(B):
            if s[2] == 1: continue
            if p < w or p >= len(B) - w: continue
            fix.append(s)
    return frame, fix, Q

if __name__ == "__main__":
    w = int(sys.argv[2]); secs = float(sys.argv[3])
    rules = [tuple(int(a) for a in s.split(":")) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
    for J in [int(a) for a in sys.argv[1].split(",")]:
        k = (J - 1) // 2
        frame, fix, Q = template(k, w)
        st, prs = solve_frame(J, frame + fix, Q, secs, obj=mkobj(rules) if rules else None)
        print(J, k % 4, st, flush=True)
        if prs:
            json.dump(dict(J=J, prs=prs, Q=Q), open(f"t2_{J}.json", "w"))
            fs = set(frame + fix)
            print("   ", [(b, l, t, b + t) for b, l, t in prs if (b, l, t) not in fs])
