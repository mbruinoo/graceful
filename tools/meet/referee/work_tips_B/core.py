# core.py : referee B's own tools, written from the definitions (nothing imported from src/tips).
# A diagram is (E, s): E = list of edges on node names, s = dict node -> slot 0..n-1.
def graceful(E, s):
    n = len(s)
    if sorted(s.values()) != list(range(n)) or len(E) != n-1: return False
    if sorted(abs(s[a]-s[b]) for a, b in E) != list(range(1, n)): return False
    adj = {u: [] for u in s}
    for a, b in E: adj[a].append(b); adj[b].append(a)
    seen = {next(iter(s))}; st = list(seen)
    while st:
        for w in adj[st.pop()]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen) == n
def leaves(E, s):
    d = {u: 0 for u in s}
    for a, b in E: d[a] += 1; d[b] += 1
    return [u for u in s if d[u] == 1]
def alone(E, s, y):                      # delete the leaf y, close the slot, test from the definition
    z = s[y]
    return graceful([e for e in E if y not in e], {u: x-(x > z) for u, x in s.items() if u != y})
def alone_rule(E, s, y):                 # bracket rule T1
    e = next(e for e in E if y in e); d = abs(s[e[0]]-s[e[1]])
    return all((min(s[a], s[b]) < s[y] < max(s[a], s[b])) == (abs(s[a]-s[b]) > d) for a, b in E if y not in (a, b))
def cut(E, s):                           # c with every arc from a slot < c to a slot >= c, or None
    if not E: return 1
    c = min(max(s[a], s[b]) for a, b in E)
    return c if all(min(s[a], s[b]) < c for a, b in E) else None
def depth(E, s, q):
    c = cut(E, s); return c-1-s[q] if s[q] < c else s[q]-c
def fill(E, s, q, legs):                 # legs: lists of offsets from q towards the gap (q = 0); new slots go into the gap
    c = cut(E, s); M = sum(map(len, legs)); left = s[q] < c
    t = {u: x+(M if x >= c else 0) for u, x in s.items()}; F = list(E); new = []
    for l in legs:
        p = q
        for x in l:
            w = ('n', len(t)); t[w] = t[q]+x if left else t[q]-x; F.append((p, w)); p = w
        new.append(p)
    return F, t, new                     # new = last nodes of the legs
def nest(K, t):
    S = 2*K+2*t+1; return [(i, S-i) if i % 2 == 0 else (S-i, i) for i in range(t+1, t+K+1)]
def zig(t):                              # the added path of 2t+1 nodes
    r = [2*t+1]
    for j in range(1, t+1): r += [2*t+1-j, 2*t+1+j]
    return r
def addleaf(E, s, v): w = ('l', len(s)); s = dict(s); s[w] = len(s); return E+[(v, w)], s
def okfill(legs, t):
    M = sum(map(len, legs)); sl = sorted(x for l in legs for x in l)
    L = sorted(abs(a-b) for l in legs for a, b in zip((0,)+tuple(l), l))
    return sl == list(range(t+1, t+M+1)) and L == list(range(1, M+1))
