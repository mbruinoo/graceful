"""cutscan.py CLASS j n0 lo hi : CLASS = S0 (all bare on one side) or S (all interior bare on one side).  Pairs (word, node) with no usable cut, per size; all words."""
import sys, cuts
K, j, n0, lo, hi = sys.argv[1], *map(int, sys.argv[2:6]); cuts.j = j; cuts.n0 = n0
def core(N):
    """words of exactly N nodes with all 0s at indices of one parity e, 'first letter index 0'"""
    out = set()
    for e in (0, 1):
        by = {0: [""]}
        for n in range(N):
            for w in by.get(n, []):
                if len(w) % 2 == e: by.setdefault(n + 1, []).append(w + "0")
                by.setdefault(n + 2, []).append(w + "1")
        out |= set(by.get(N, []))
    return out
def words(N):
    W = set(core(N))
    if K == "S":
        W |= {"0" + w for w in core(N - 1)} | {w + "0" for w in core(N - 1)} | {"0" + w + "0" for w in core(N - 2)}
    return sorted(W)
if __name__ == "__main__":
    for n in range(lo, hi + 1):
        B = 0; ex = []; W = words(n)
        for w in W:
            o = cuts.bad(w); B += len(o)
            if o and len(ex) < 4: ex.append((w, o[:2]))
        print("n=%d words %d without a usable cut %d %s" % (n, len(W), B, ex)); sys.stdout.flush()
