# rooted trees as sorted nested tuples; P(T,v) through pgrid
import subprocess, functools, itertools, os
BUILD = os.environ.get("PAIRS_BUILD", "/tmp/pairs_build")

@functools.lru_cache(None)
def trees(n):
    """all rooted trees with n nodes, each the sorted tuple of the trees at its children"""
    if n == 1: return ((),)
    out = set()
    def forests(left, mx):
        if left == 0: yield (); return
        for s in range(min(left, mx), 0, -1):
            for t in trees(s):
                for rest in forests(left - s, s): yield (t,) + rest
    for f in forests(n - 1, n - 1): out.add(tuple(sorted(f)))
    return tuple(sorted(out))

def size(t): return 1 + sum(map(size, t))

def parents(t):
    """preorder parent list and, for each node, the previous identical sibling (0 = none)"""
    par, tw = [], []
    cnt = [0]
    def rec(t, me):
        prev, pid = None, 0
        for c in t:
            cnt[0] += 1; i = cnt[0]
            par.append(me); tw.append(pid if c == prev else 0)
            prev, pid = c, i
            rec(c, i)
    rec(t, 0)
    return par, tw

def grids(ts):
    """P for each tree as a tuple of row bitmasks (row a = lengths b, bit b-1)"""
    inp = []
    for t in ts:
        par, tw = parents(t)
        inp.append(" ".join(map(str, [len(par)] + par + tw)))
    r = subprocess.run([BUILD + "/pgrid"], input="\n".join(inp) + "\n", capture_output=True, text=True, check=True)
    return [tuple(map(int, l.split())) for l in r.stdout.splitlines()]

def pairs(g): return {(a + 1, b + 1) for a, r in enumerate(g) for b in range(len(g)) if r >> b & 1}

def name(t): return "(" + "".join(map(name, t)) + ")"

def odd_family(t):
    """every node other than v has an odd number of neighbours (even number of children)"""
    def ok(c): return len(c) % 2 == 0 and all(map(ok, c))
    return all(map(ok, t))
