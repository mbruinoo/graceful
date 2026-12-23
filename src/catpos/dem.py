"""dem.py j < words : all allowed demands (w v t P Q j pl pr), parity asked at every end letter, with t in the lower half (turning inside out); optional second argument: keep only v within that many steps of an end; third: random sample size per word"""
import sys, random
j = int(sys.argv[1]); E = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9; S = int(sys.argv[3]) if len(sys.argv) > 3 else 0; random.seed(1)
def demands(w, j):
    L = len(w); N = [(i, 0) for i in range(L)] + [(i, 1) for i in range(L) if w[i] == "1"]; side = [(i + l) % 2 for i, l in N]; f = [side.count(0), side.count(1)]; n = len(N)
    need = ((n - 1) * (n - 2) // 2 - sum(k * (k - 1) // 2 for k in f)) % 2; two = [i for i in range(L) if (i > 0) + (i < L - 1) + (w[i] == "1") == 2]
    for v, (i, l) in enumerate(N):
        A = [(1, 0), (1, 1), (2, 0), (2, 1)] if i >= 1 else [(0, -1)]; B = [(1, 0), (1, 1), (2, 0), (2, 1)] if i <= L - 2 else [(0, -1)]
        free = [k for k in two if k != v and not (k == 0 and i >= 1) and not (k == L - 1 and i <= L - 2)]
        for t in range((f[side[v]] + 1) // 2):
            for P, pl in A:
                for Q, pr in B:
                    if not free and (((t if v in two else 0) + (pl if w[0] == "1" and i >= 1 else 0) + (pr if w[-1] == "1" and i <= L - 2 else 0)) % 2 != need): continue
                    yield v, i, "%s %d %d %d %d %d %d %d" % (w, v, t, P, Q, j, pl, pr)
if __name__ == "__main__":
    for w in sys.stdin:
        w = w.strip(); D = [q for v, i, q in demands(w, j) if min(i, len(w) - 1 - i) <= E]
        if S and len(D) > S: D = random.sample(D, S)
        print("\n".join(D))
