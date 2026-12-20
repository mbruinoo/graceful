"""Independent replay of chains printed by ./shift with DUMP=1 DUMPK=k (written 20 Dec 2026).
Extends src/peelreplay/replay.py: besides START / L / D steps there are repair lines  R TYPE v0 v1 ... (the new line, as vertex ids, left to right).
After every step the line must be a graceful line of the induced subtree on the placed vertices (induced subgraph is a tree).
Each repair is checked against its stated type: shift = one dot moved, rest in order; block = two adjacent blocks exchanged; swap = two dots exchanged;
flip = one stretch reversed; peel = one dot removed (a leaf of the placed subtree; this changes the dot count, everything else keeps tree and dot count).
usage: DUMP=1 DUMPK=20 ./shift shift 2 < trees | python3 verify.py"""
import sys
def graceful(order, E):
    pos = {v: i for i, v in enumerate(order)}; m = len(order)
    ed = [(a, b) for a, b in E if a in pos and b in pos]
    if len(ed) != m - 1: return False
    if {abs(pos[a] - pos[b]) for a, b in ed} != set(range(1, m)): return False
    # tree check: connected (m-1 edges and all lengths 1..m-1 distinct does not alone imply connected)
    adj = {v: [] for v in order}
    for a, b in ed: adj[a].append(b); adj[b].append(a)
    seen = {order[0]}; st = [order[0]]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == m
def rel(old, new, ty):
    n = len(old)
    if ty == "peel": return len(new) == n - 1 and [x for x in old if x in set(new)] == new
    if len(new) != n or sorted(old) != sorted(new) or old == new: return False
    if ty == "shift": return any(old[:i] + old[i+1:] == [x for x in new if x != old[i]] for i in range(n))
    if ty == "swap": return sum(a != b for a, b in zip(old, new)) == 2
    if ty == "flip":
        d = [i for i in range(n) if old[i] != new[i]]; return old[d[0]:d[-1]+1][::-1] == new[d[0]:d[-1]+1]
    if ty == "block":
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n + 1):
                    if old[:i] + old[j:k] + old[i:j] + old[k:] == new: return True
        return False
    return False
nt = ok = 0; fullbuilt = 0
for ln in sys.stdin:
    t = ln.split()
    if not t: continue
    if t[0] == "TREE":
        tag, n = t[1], int(t[2]); nums = list(map(int, t[4:])); E = list(zip(nums[0::2], nums[1::2])); order = None; nrep = 0
    elif t[0] == "START":
        order = [int(t[1]), int(t[2])]; assert graceful(order, E), (tag, "start")
    elif t[0] in ("L", "D"):
        new = sorted((int(x.split(":")[0]), int(x.split(":")[1])) for x in t[1:]); m = len(order) + len(new)
        taken = {x for x, _ in new}; free = [x for x in range(m) if x not in taken]; res = [None] * m
        for i, v in enumerate(order): res[free[i]] = v
        for x, w in new: assert w not in order; res[x] = w
        for x, w in new:
            nb = [a if b == w else b for a, b in E if w in (a, b) and (a if b == w else b) in res]
            assert len(nb) == 1 and nb[0] in order, (tag, ln, "new vertex not a leaf on an old vertex")
        order = res; assert graceful(order, E), (tag, ln.strip(), "not graceful")
    elif t[0] == "R":
        ty = t[1]; new = list(map(int, t[2:])); assert rel(order, new, ty), (tag, ty, "repair is not a", ty)
        order = new; assert graceful(order, E), (tag, "repair result not graceful"); nrep += 1
    elif t[0] == "END":
        claimed = int(t[1]); assert claimed == len(order), (tag, "claimed length differs"); nt += 1; fullbuilt += len(order) == n
        print("%s: %d dots, ended with %d placed, %d repairs; graceful at every step" % (tag, n, len(order), nrep))
print("verified %d chains, %d complete" % (nt, fullbuilt))
