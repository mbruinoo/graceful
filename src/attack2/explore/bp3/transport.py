# transport.py: take a riffle solution at J0 (Family 3), keep its boundary windows in local
# coordinates (domain anchors 0, 2k, 4k+2; shift anchors -k, 0, k), regenerate the bulk by the
# riffle formula for J = J0 + 4m, and check BP_J (with (II) by match_B).
import sys, json
from riffle import pins, extra_from
from m1 import solve, show
from bp import check_bp, match_B


def windows(J, sh, w, dc):
    k = (J - 1) // 2; P = pins(J, w, dc); out = []
    for x in range(1, 2 * J + 1):
        if x in P: continue
        t = sh[x]
        a = min((0, 2, 4), key=lambda a: abs(x - a * k))
        i = min((0, 1, 2, 3, 4), key=lambda i: abs(x + t - i * k))
        out.append((a, x - a * k, i - a, t - (i - a) * k))
    return out


def build(J, win, w, dc):
    k = (J - 1) // 2; sh = dict(pins(J, w, dc))
    for ai, xo, si, to in win:
        x = ai * k + xo; t = si * k + to
        if x in sh: return None
        sh[x] = t
    if sorted(sh) != list(range(1, 2 * J + 1)): return None
    return sh


def verify(J, sh):
    part = {}
    for x in range(1, 2 * J + 1): part.setdefault(sh[x], []).append(x)
    part = {t: sorted(p) for t, p in part.items()}
    if len(part) != J: return "fibres"
    mb = match_B(J, [p[0] for p in part.values()])
    if mb is None: return "nomatch"
    return check_bp(J, part, {t: mb[p[0]] for t, p in part.items()})


if __name__ == "__main__":
    J0, w, dc = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    r, dt = solve(J0, 300, extra=extra_from(pins(J0, w, dc)))
    print("J0", J0, round(dt, 1), r if isinstance(r, str) else "SAT", flush=True)
    if isinstance(r, str): sys.exit()
    sh = {x: t for t, p in r[0].items() for x in p}
    win = windows(J0, sh, w, dc)
    json.dump(dict(J0=J0, w=w, dc=dc, win=win), open(f"win_{J0}_{w}_{dc}.json", "w"))
    for J in range(J0 % 4 + 4 * 3, 200, 4):
        s = build(J, win, w, dc)
        print(J, "overlap" if s is None else verify(J, s), flush=True)
