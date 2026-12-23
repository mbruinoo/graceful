"""pairs.py FILE NMAX : for each size: over all words, share of (p,q) pairs present, least number of entries in a row (= positions of the last node when the first is fixed), words not full at the last node, share rebuilt by joining alone."""
import sys
from collections import defaultdict
E = {}; 
def size(w): return len(w) + w.count("1")
N = int(sys.argv[2])
for l in open(sys.argv[1]):
    t = l.split(); w = t[0]
    if size(w) > N: continue
    E[w] = (int(t[1]), int(t[2]), {tuple(map(int, x.split(","))) for x in t[3:]})
def classes(w):
    """(size of class of first node, size of other class)"""
    A = B = 0
    for i, c in enumerate(w):
        if i % 2: B += 1; A += c == "1"
        else: A += 1; B += c == "1"
    return A, B
def join(w):
    f, l, _ = E[w]; out = set()
    for i in range(1, len(w)):
        x, y = w[:i], w[i:]; fx, lx, Sx = E[x]; fy, ly, Sy = E[y]; n1, n2 = classes(x); same = (len(w) - 1) % 2 == 0; s = n1 if same else n2
        by = defaultdict(list)
        for d, q in Sy: by[d].append(q)
        for p, r in Sx:
            for q in by.get(lx - 1 - r, ()): out.add((p, q + s)); out.add((f - 1 - p, l - 1 - q - s))
    return out
if __name__ == "__main__":
    G = defaultdict(list)
    for w in E: G[size(w)].append(w)
    for n in sorted(G):
        tot = have = jn = 0; mr = 99; nf = []; ex = 0; rows = 0; low = []
        for w in G[n]:
            f, l, S = E[w]; tot += f * l; have += len(S); J = join(w) if n > 1 else S; assert J <= S, w; jn += len(J); ex += J == S
            c = [sum(q == b for _, q in S) for b in range(l)]
            if min(c) == 0: nf.append(w)
            else:
                if min(c) < mr: mr = min(c); low = [w]
                elif min(c) == mr: low.append(w)
        print("n=%d words %d: pairs present %.4f of all; by joining %.4f of present, all of them for %d words; last node not full: %d %s; least row otherwise %d (%d words, %s)" % (n, len(G[n]), have / tot, jn / have, ex, len(nf), nf[:9], mr, len(low), low[:3]))
