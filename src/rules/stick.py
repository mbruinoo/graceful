"""Where the induction for R sticks, on one tree (README 38's tree).

Take T' with root v and marked node p. A labelling is "ready at p" if a new leaf on p can be put in (every number at
or above its place moves up by one) so that the result is graceful. The natural induction step takes a labelling of
T' - z ready at p and puts the leaf z back. It needs a ready labelling of T' from which z comes off alone and leaves
a labelling that is still ready. This lists all labellings of T' with v on 0 and counts how many have such a z.
    python3 stick.py
"""

TREE = "((()()())(()())[(()())])"

def parse(s):
    par, stack, mark = [], [], None
    for ch in s:
        if ch in "([":
            i = len(par)
            par.append(stack[-1] if stack else None)
            if ch == "[":
                mark = i
            stack.append(i)
        else:
            stack.pop()
    return par, mark

def labellings(par):
    n = len(par)
    lab, used, lens = [0] * n, {0}, set()
    def rec(i):
        if i == n:
            yield list(lab); return
        for a in range(n):
            d = abs(a - lab[par[i]])
            if a in used or d in lens:
                continue
            lab[i] = a; used.add(a); lens.add(d)
            yield from rec(i + 1)
            used.discard(a); lens.discard(d)
    yield from rec(1)

def graceful(edges, lab):
    n = len(lab)
    return sorted(lab.values()) == list(range(n)) and sorted(abs(lab[a] - lab[b]) for a, b in edges) == list(range(1, n))

def ports(edges, lab, p):
    """places s > 0 where a new leaf on p can take the number s"""
    out = []
    for s in range(1, len(lab) + 1):
        m = {u: l + (l >= s) for u, l in lab.items()}
        m["y"] = s
        if graceful(edges + [(p, "y")], m):
            out.append(s)
    return out

def without(edges, lab, z):
    s = lab[z]
    return [e for e in edges if z not in e], {u: l - (l > s) for u, l in lab.items() if u != z}

def run(tree=TREE):
    par, p = parse(tree)
    n = len(par)
    E = [(par[i], i) for i in range(1, n)]
    deg = [sum(u in e for e in E) for u in range(n)]
    total = ready = stepping = alone = 0
    example = None
    for L in labellings(par):
        total += 1
        lab = dict(enumerate(L))
        if not ports(E, lab, p):
            continue
        ready += 1
        off = []
        for z in range(1, n):
            if deg[z] == 1:
                F, M = without(E, lab, z)
                if graceful(F, M):
                    off.append((z, bool(ports(F, M, p))))
        alone += bool(off)
        stepping += any(r for z, r in off)
        if example is None and off:
            example = (L, ports(E, lab, p), off)
    print(f"{tree}: {n} nodes, {total} labellings with v on 0, {ready} ready at p,"
          f" {alone} of those have a leaf that comes off alone, {stepping} leave a labelling still ready at p")
    return par, p, example

def canon(adj, v, pa, p):
    return ("[" if v == p else "(") + "".join(sorted(canon(adj, u, v, p) for u in adj[v] if u != pa)) + (
        "]" if v == p else ")")

def sweep(top=11):
    """smallest (T', v, p) that no one-leaf step from a smaller ready labelling reaches, all rooted trees to `top`"""
    trees = {"()": [None]}
    for n in range(2, top + 1):
        new = {}
        for par in trees.values():
            for q in range(n - 1):
                g = par + [q]
                adj = [[] for _ in g]
                for i in range(1, n):
                    adj[i].append(g[i]); adj[g[i]].append(i)
                new.setdefault(canon(adj, 0, None, None), g)
        trees = new
        asked = stuck = 0
        first = None
        for par in trees.values():
            E = [(par[i], i) for i in range(1, n)]
            adj = [[] for _ in par]
            for a, b in E:
                adj[a].append(b); adj[b].append(a)
            if len(adj[0]) < 3:
                continue
            done = set()
            labs = None
            for p in range(1, n):
                k = canon(adj, 0, None, p)
                if len(adj[p]) < 2 or k in done:
                    continue
                done.add(k)
                leaves = [z for z in range(1, n) if len(adj[z]) == 1
                          and len(adj[0]) - (par[z] == 0) >= 3 and (par[z] != p or len(adj[p]) > 2)]
                if not leaves:
                    continue
                asked += 1
                if labs is None:
                    labs = [dict(enumerate(L)) for L in labellings(par)]
                ok = False
                for lab in labs:
                    if not ports(E, lab, p):
                        continue
                    for z in leaves:
                        F, M = without(E, lab, z)
                        if graceful(F, M) and ports(F, M, p):
                            ok = True
                            break
                    if ok:
                        break
                if not ok:
                    stuck += 1
                    first = first or k
        print(f"{n} nodes: {asked} requests, {stuck} reached by no step" + (f", first {first}" if first else ""),
              flush=True)

if __name__ == "__main__":
    import sys
    par, p, ex = run()
    print("parents", par, "p", p)
    print("example labels, ports, (leaf, still ready):", ex)
    sweep(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
