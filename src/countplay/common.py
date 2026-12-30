"""Shared by the counting player: the game (whole tree known), test trees as in src/learned, the exact counter."""
import os, sys, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "learned"))
from play import Tree, random_tree, awkward
from model import runs_of, dead

HERE = os.path.dirname(os.path.abspath(__file__))


def canon(t, b):
    c = t.cache.get(("c", b))
    if c is None:
        c = t.cache["c", b] = "(" + "".join(sorted(canon(t, k) for k in t.kids(b))) + ")"
    return c


def start(t, v):
    """position = (used mask, waiting list of (x, tuple of child branches still to hang))"""
    return (1, ((0, tuple(t.kids((v, -1)))),))


def moves(t, n, pos):
    """every (waiting node, branch up to isomorphism, new number): (position, multiplicity)"""
    used, waiting = pos
    l = n - bin(used).count("1")
    out = []
    for i, (x, br) in enumerate(waiting):
        names = [canon(t, c) for c in br]
        for j, c in enumerate(br):
            if names[j] in names[:j]:
                continue
            for y in (x - l, x + l):
                if not 0 <= y < n or used >> y & 1:
                    continue
                now = used | 1 << y
                free = ~now & ((1 << n) - 1)
                if bin(free & ~(free << 1)).count("1") > 3:
                    continue
                w = list(waiting[:i] + waiting[i + 1:])
                if len(br) > 1:
                    w.append((x, br[:j] + br[j + 1:]))
                ks = t.kids(c)
                if ks:
                    w.append((y, tuple(ks)))
                out.append(((now, tuple(w)), names.count(names[j])))
    return out


def is_dead(n, pos):
    used, w = pos
    return dead(n, n - bin(used).count("1"), used, [(x,) for x, _ in w])


def text(t, pos):
    used, w = pos
    return f"{used} {len(w)} " + " ".join(f"{x} {len(br)} " + " ".join(canon(t, c) for c in br) for x, br in w)


def exact(n, texts):
    out = subprocess.run([os.path.join(HERE, "count")], input=f"{n}\n" + "\n".join(texts) + "\n", capture_output=True, text=True, check=True).stdout.split()
    assert len(out) == len(texts)
    return [float(v) for v in out]


def test_trees(n, per=40):
    """the same trees as the table of src/learned/WRITEUP.md"""
    rng = random.Random(n)
    return [("random", [Tree(random_tree(n, rng)) for _ in range(per)]), ("awkward", [Tree(a) for a in awkward(n, per, rng)])]
