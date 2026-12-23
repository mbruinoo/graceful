"""full.py LO HI : requests "v on place t" (no demand at the ends) for all words of class S (one of each mirror pair), all v, t in the lower half, except odd t if v is the only node with two neighbours.  Pipe into out/request, then vcert.py."""
import sys
def words(n):
    out = set()
    def go(w, m, e):
        if m == n: out.add(min(w, w[::-1])); return
        if m + 2 <= n: go(w + "1", m + 2, e)
        if not w: go("0", 1, None)
        elif m + 1 == n: go(w + "0", n, e)
        elif e is None or e == len(w) % 2: go(w + "0", m + 1, len(w) % 2)
    go("", 0, None); return sorted(out)
if __name__ == "__main__":
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        for w in words(n):
            L = len(w); side = [i % 2 for i in range(L)] + [1 - i % 2 for i in range(L) if w[i] == "1"]; two = [i for i in range(L) if (i > 0) + (i < L - 1) + int(w[i]) == 2]
            for v in range(n):
                f = side.count(side[v])
                if two == [v]: assert n % 2 and f % 2
                for t in range((f + 1) // 2):
                    if two == [v] and t % 2: continue
                    print(w, v, t, 0, 0, 5, -1, -1)
