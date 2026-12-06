# freeanch.py: riffle / g3 skeleton with extra free windows around chosen domain anchors.
import sys
from win import solve_win
import riffle2, g3
def unpin(J, P, anchors, rad):
    k = (J - 1) // 2
    bad = set()
    for x in P:
        if any(abs(x - a * k) <= rad for a in anchors): bad.add(P[x])
    return {x: t for x, t in P.items() if t not in bad}
if __name__ == "__main__":
    kind, anchors, rad, secs = sys.argv[1], [float(a) for a in sys.argv[2].split(",")], int(sys.argv[3]), float(sys.argv[4])
    for J in [int(x) for x in sys.argv[5].split(",")]:
        P = riffle2.pins(J, 4, 4, 4, 4, 4, 4, 0) if kind == "r" else g3.pins(J, 3, 3, 3, 3, 3, 3)
        P = unpin(J, P, anchors, rad)
        r, dt = solve_win(J, P, secs, noII=len(sys.argv) > 6)
        print(kind, anchors, rad, J, len(P), round(dt, 1), r if isinstance(r, str) else "SAT", flush=True)
