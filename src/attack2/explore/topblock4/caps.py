"""The offset-0 caps of src/rules/len2/rule.py, used at offset m with a gap of size n+e.

cap_c(n) (rule.py) is a graph on [n+1, 2n+dd] u [3n+dd+1, 6n+2c].  Here the high part is moved up by e:
labels > 2n+dd get +e.  The result `capg(c, n, e)` is returned as legs (inner, outer).
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'rules', 'len2'))
import rule
from core import check

def graph_to_legs(E):
    """E: edges (u, w, kind); '+' means label u+w, '-' means o*=u, x*=w, label u-w.  Orient cycles."""
    adj = {}
    for i, (u, w, kd) in enumerate(E):
        adj.setdefault(u, []).append(i); adj.setdefault(w, []).append(i)
    if any(len(a) != 2 for a in adj.values()): return None
    used = [False] * len(E); legs = []
    def walk(start, e0):
        cur, e = start, e0
        while True:
            used[e] = True; u, w, kd = E[e]
            nxt = w if u == cur else u
            if kd == '+': legs.append((cur + nxt, cur))
            else:
                if (cur, nxt) != (u, w): return False
                legs.append((cur - nxt, cur))
            cur = nxt
            if cur == start: return True
            nx = [i for i in adj[cur] if not used[i]]
            if not nx: return False
            e = nx[0]
    for i, (u, w, kd) in enumerate(E):
        if kd == '-' and not used[i]:
            if not walk(u, i): return None
    for v in sorted(adj):
        for i in adj[v]:
            if not used[i]:
                if not walk(v, i): return None
    return legs

def capg_edges(c, n, e):
    dd = rule.CAP_DATA[c]['dd']
    s = lambda z: z + e if z > 2 * n + dd else z
    return [(s(u), s(w), kd) for (u, w, kd) in rule.cap(c, n)]

def capg(c, n, e):
    return graph_to_legs(capg_edges(c, n, e))

def cap_labels(c, n, e):
    dd = rule.CAP_DATA[c]['dd']
    return set(range(n + 1, 2 * n + dd + 1)) | set(range(3 * n + dd + 1 + e, 6 * n + 2 * c + e + 1))

def cap_ok(c, n, e):
    """standalone validity: legs use exactly the cap labels as labels and as numbers, |u-v| < u"""
    try: L = capg(c, n, e)
    except Exception: return False
    if L is None: return False
    lab = sorted([u for u, v in L] + [v for u, v in L])
    num = sorted([u for u, v in L] + [abs(u - v) for u, v in L])
    S = sorted(cap_labels(c, n, e))
    return lab == S and num == S and all(0 < abs(u - v) < u for u, v in L)

if __name__ == "__main__":
    for c in (2, 3, 5, 6, 8, 9):
        for e in range(-3, 4):
            bad = [n for n in range(0, 60) if not cap_ok(c, n, e)]
            print("cap", c, "gap n%+d" % e, "fails for n in", bad if len(bad) < 15 else bad[:15] + ['...'])
