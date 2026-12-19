"""Independent replay of a build chain (single-leaf and two-leaf gap inserts) written by the main session.
Input on stdin: blocks  TREE tag n root a b a b ... / START u v / L label:vertex / D label:vertex label:vertex / END.
New vertices take the stated labels in the NEW numbering; old dots keep their order. After every step the line
must be a graceful line of the induced subtree, which must be a tree with each new vertex a leaf of it.
  git show origin/claude/gallant-cray-edbmih:src/attack2/explore/peel/ld/ld.chain | python3 src/peelreplay/replay.py"""
import sys
def check(lab, E, tag, step):
    vs = set(lab); m = len(vs)
    assert sorted(lab.values()) == list(range(m)), (tag, step, "labels")
    ed = [(a, b) for a, b in E if a in vs and b in vs]
    assert len(ed) == m - 1, (tag, step, "not a tree")
    assert {abs(lab[a] - lab[b]) for a, b in ed} == set(range(1, m)), (tag, step, "not graceful")
tag = None
for ln in sys.stdin:
    t = ln.split()
    if not t: continue
    if t[0] == "TREE":
        tag, n = t[1], int(t[2]); nums = list(map(int, t[4:])); E = list(zip(nums[0::2], nums[1::2])); steps = [0, 0]
        assert len(E) == n - 1
    elif t[0] == "START":
        u, v = int(t[1]), int(t[2]); assert (u, v) in E or (v, u) in E; lab = {u: 0, v: 1}; check(lab, E, tag, "start")
    elif t[0] in "LD":
        new = sorted((int(x.split(":")[0]), int(x.split(":")[1])) for x in t[1:])
        assert len(new) == (1 if t[0] == "L" else 2)
        m = len(lab) + len(new); taken = {x for x, _ in new}; free = [x for x in range(m) if x not in taken]
        old = sorted(lab, key=lab.get); lab = {w: free[i] for i, w in enumerate(old)}
        for x, w in new:
            assert w not in lab; lab[w] = x
        for x, w in new:  # each new vertex is a leaf of the current subtree, hung on an OLD vertex
            nb = [a if b == w else b for a, b in E if w in (a, b) and a in lab and b in lab]
            assert len(nb) == 1 and nb[0] in old, (tag, ln, "new vertex not a leaf on an old vertex")
        check(lab, E, tag, ln.strip()); steps[len(new) - 1] += 1
    elif t[0] == "END":
        assert len(lab) == n
        print("%s: %d dots, built from one edge with %d single inserts and %d double inserts; graceful at every step" % (tag, n, steps[0], steps[1]))
