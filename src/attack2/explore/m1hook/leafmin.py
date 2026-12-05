# Leaf pairing for the explicit 3-block slot pairing (see REPORT): minimise blocks, print with lengths.
import sys
from slotmin import leaves
def H_of(J):
    if J % 2: k = (J-1)//2; return [2] + list(range(k+1, 2*k+2)) + list(range(2*k+5, 3*k+4))
    k = J//2; return [2] + list(range(k+1, 2*k+2)) + list(range(2*k+4, 3*k+2))
def fmtl(P):
    out = []; P = sorted(P); used = set()
    for p in P:
        if p in used: continue
        blk = [p]; used.add(p)
        while True:
            h, c = blk[-1]; nxt = [q for q in [(h+1, c-1), (h+1, c+1)] if q in P and q not in used and (q[1] > q[0]) == (c > h)]
            if not nxt: break
            blk.append(nxt[0]); used.add(nxt[0])
        a, b = blk[0], blk[-1]
        out.append(f"[{a[0]}..{b[0]}]->[{a[1]}..{b[1]}]({abs(a[1]-a[0])}..{abs(b[1]-b[0])})" if len(blk) > 1 else f"{p[0]}->{p[1]}({abs(p[1]-p[0])})")
    return " ".join(out)
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        r = leaves(J, H_of(J), secs)
        print(f"J={J} k={J//2}", r if isinstance(r, str) else f"blocks={r[1]} opt={r[2]}: {fmtl(r[0])}", flush=True)
