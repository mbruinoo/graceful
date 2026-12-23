"""table.py [DEG] : caterpillars among the exact slot sets of src/slots (scratch store: slots/all.txt.gz to 16 nodes, slots/d3_17, d3_18 for a root with at most 2 branches). For every caterpillar C and node v: positions v
takes in alpha-labellings against those the balance rule allows. Shape word: one letter per spine node, - (no leaf), 1 (one leaf), 2..; the spine includes the two end nodes that carry leaves only through the ends: written as a longest path with
its extra leaves, so the letters at the two ends are always -. v = [x] on the path or (x) a leaf hanging at x."""
import sys, gzip
from collections import Counter, defaultdict
DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 3
def parse(s):
    ad = []; st = []
    for c in s:
        if c == "(":
            ad.append([]); k = len(ad) - 1
            if st: ad[k].append(st[-1]); ad[st[-1]].append(k)
            st.append(k)
        else: st.pop()
    return ad
def word(ad):
    """longest path with extra leaves; v = node 0"""
    n = len(ad)
    if n == 1: return "[-]"
    I = [x for x in range(n) if len(ad[x]) > 1]
    if not I: return "[-]-"
    sp = {x: [y for y in ad[x] if len(ad[y]) > 1] for x in I}
    if any(len(q) > 2 for q in sp.values()): return None
    st = next(x for x in I if len(sp[x]) <= 1); S = [st]; p = -1
    while True:
        q = [y for y in sp[S[-1]] if y != p]
        if not q: break
        p = S[-1]; S.append(q[0])
    def w(S):
        out = []
        L = [[y for y in ad[x] if len(ad[y]) == 1] for x in S]
        a = L[0][:]; b = L[-1][:]
        if 0 in a: a.remove(0); a.insert(0, 0)
        e0 = a[0]; L[0].remove(e0); b = L[-1][:]
        if 0 in b: b.remove(0); b.insert(0, 0)
        e1 = b[0]; L[-1].remove(e1); f = lambda x, l: ("[%s]" if x == 0 else "(%s)" if 0 in l else "%s") % ("-" if not l else str(len(l)))
        return f(e0, []) + "".join(f(x, l) for x, l in zip(S, L)) + f(e1, [])
    return min(w(S), w(S[::-1]))
def bits(m): return [i for i in range(40) if m >> i & 1]
def rows():
    for f, lo, hi in (("all", 1, 16),) + ((("d3_17", 17, 17), ("d3_18", 18, 18)) if DEG == 3 else ()):
        for l in gzip.open("out/%s.gz" % f, "rt"):
            t = l.split(); n = len(t[0]) // 2
            if not lo <= n <= hi: continue
            ad = parse(t[0])
            if max(len(a) for a in ad) > DEG: continue
            w = word(ad)
            if w: yield n, w, int(t[1]), int(t[2]), int(t[3]), t[0]
if __name__ == "__main__":
    tot = Counter(); bad = Counter(); L = defaultdict(list); full = Counter(); S0 = Counter()
    for n, w, f, S, B, nm in rows():
        tot[n] += 1; full[n] += S == (1 << f) - 1
        if S != B: bad[n] += 1; L[n].append((w, f, bits(B & ~S), bits(S)))
    for n in sorted(tot): 
        ends = sum(set(m) == {0, f - 1} for _, f, m, _ in L[n]); print("n=%d: pairs %d, full %d, not as balance allows %d, of these only the two ends missing %d" % (n, tot[n], full[n], bad[n], ends))
    for n in sorted(L):
        if n <= 9 or DEG == 3:
            for w, f, m, s in sorted(L[n], key=lambda x: (set(x[2]) == {0, x[1] - 1}, x[0])): print("  n=%d %-24s side %d missing %s" % (n, w, f, m))
