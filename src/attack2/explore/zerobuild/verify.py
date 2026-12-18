# verify.py CHAINFILE... : replay zb chains from the definitions, independently of zb.cpp.
# Each block: "TREE tag n r u v u v ...", "START r x", then moves "K X:w X:w ..." (new labels in the new numbering,
# new vertex for each), "END".  Checks after every step: the labelled vertices form a subtree of T, the labelling is
# graceful (edge lengths exactly 1..m), r has label 0; and the move type: L/D/T = each new vertex has its one labelled
# neighbour among OLD vertices; P = exactly one new vertex a hangs on an old vertex, the other new vertex hangs on a.
# Old label z -> the z-th label (in increasing order) not among the new ones.  At the end every vertex is labelled.
import sys
from collections import Counter
def check(block):
    head = block[0].split(); tag, n, r = head[1], int(head[2]), int(head[3]); ed = list(map(int, head[4:]))
    adj = {i: set() for i in range(n)}
    for i in range(0, len(ed), 2): adj[ed[i]].add(ed[i + 1]); adj[ed[i + 1]].add(ed[i])
    s = block[1].split(); assert s[0] == 'START' and int(s[1]) == r; x = int(s[2]); assert x in adj[r]
    lab = {r: 0, x: 1}; kinds = Counter()
    def graceful():
        m = len(lab) - 1; Ls = sorted(abs(lab[a] - lab[b]) for a in lab for b in adj[a] if b in lab and a < b)
        assert Ls == list(range(1, m + 1)), "not graceful"; assert sorted(lab.values()) == list(range(m + 1))
        assert lab[r] == 0, "0 left r"
    graceful()
    for ln in block[2:]:
        p = ln.split(); K = p[0]; new = [tuple(map(int, t.split(':'))) for t in p[1:]]; kinds[K] += 1
        k = len(new); assert k == {'L': 1, 'D': 2, 'P': 2, 'T': 3}[K]
        m = len(lab) - 1 + k; Xs = [q for q, w in new]; assert len(set(Xs)) == k and all(0 <= q <= m for q in Xs)
        free = [z for z in range(m + 1) if z not in Xs]
        lab = {v: free[z] for v, z in lab.items()}
        old = set(lab)
        for q, w in new: assert w not in lab; lab[w] = q
        nw = [w for q, w in new]
        if K in 'LDT':
            for w in nw: nb = [y for y in adj[w] if y in lab]; assert len(nb) == 1 and nb[0] in old, "not a leaf on an old vertex"
        else:
            hang = [w for w in nw if len([y for y in adj[w] if y in old]) == 1]; assert len(hang) == 1
            a = hang[0]; b = [w for w in nw if w != a][0]
            assert [y for y in adj[a] if y in lab and y not in old] == [b] and [y for y in adj[b] if y in lab] == [a]
        graceful()
    assert len(lab) == n, "not all of T"
    return tag, n, r, kinds
ok = bad = 0
for fn in sys.argv[1:]:
    blk = None
    for line in open(fn):
        line = line.strip()
        if line.startswith('TREE'): blk = [line]
        elif line == 'END' and blk:
            try: tag, n, r, kinds = check(blk); ok += 1
            except AssertionError as e: bad += 1; print(fn, blk[0][:60], "FAIL", e)
            blk = None
        elif blk is not None: blk.append(line)
print("verified OK:", ok, "failed:", bad)
