"""Operations that take labelled trees to labelled trees (OPERATIONS.md, web/operations.json).

A labelled tree is a list of edges (a, b); a and b are the numbers on the two ends.  A tree with n nodes uses the
numbers 0 .. n-1 once each, so a node is named by its number.  Every operation returns either the new labelled tree
(a list of edges) or a string saying why it does not apply.  No operation assumes anything about its input: each one
tests its own conditions from the definitions.

    python3 src/ops/ops.py            run the tests (every output is checked from the definition)
"""
import itertools, random, sys

# ---------------------------------------------------------------- definitions
def size(E): return len(E) + 1
def length(e): return abs(e[0] - e[1])
def norm(E): return sorted((min(e), max(e)) for e in E)
def nbrs(E, x): return [b if a == x else a for a, b in E if x in (a, b)]

def is_tree(E):
    n = size(E)
    if {x for e in E for x in e} - set(range(n)): return False
    seen, st = {0}, [0]
    while st:
        for y in nbrs(E, st.pop()):
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == n

def is_graceful(E):
    return is_tree(E) and sorted(map(length, E)) == list(range(1, size(E)))

def boundary(E):
    """alpha-labelling: the number k with every edge joining a number <= k to a number > k; None if there is none"""
    if not is_graceful(E): return None
    if not E: return 0
    k = max(min(e) for e in E)
    return k if k < min(max(e) for e in E) else None

def is_alpha(E): return boundary(E) is not None
def renum(E, f): return norm([(f(a), f(b)) for a, b in E])

def depths(E, r):
    """(parent, depth) of every node, the tree hung from r"""
    P, D, st = {r: None}, {r: 0}, [r]
    while st:
        x = st.pop()
        for y in nbrs(E, x):
            if y not in P: P[y], D[y] = x, D[x] + 1; st.append(y)
    return P, D

def branch(E, x, parent):
    out, st = {x}, [x]
    while st:
        for y in nbrs(E, st.pop()):
            if y != parent and y not in out: out.add(y); st.append(y)
    return out

NOT_G = "the input is not a graceful labelling"
NOT_A = "the input is not an alpha-labelling"

# ---------------------------------------------------------------- one tree
def flip(E):
    """every number x becomes n-1-x"""
    if not is_graceful(E): return NOT_G
    n = size(E)
    return renum(E, lambda x: n - 1 - x)

def flip_sides(E):
    """alpha only: reverse the numbers inside each side"""
    k = boundary(E)
    if k is None: return NOT_A
    n = size(E)
    return renum(E, lambda x: k - x if x <= k else n + k - x)

def leaf_at_end(E, v):
    """new leaf on the node numbered 0 or n-1"""
    if not is_graceful(E): return NOT_G
    n = size(E)
    if v == 0: return norm(E + [(0, n)])
    if v == n - 1: return norm(renum(E, lambda x: x + 1) + [(n, 0)])
    return "the node must be numbered 0 or n-1"

def leaves_at_gap(E, l, m):
    """alpha: l leaves on the node numbered 0 and m leaves on the node numbered k+1"""
    k = boundary(E)
    if k is None: return NOT_A
    n = size(E)
    if n < 2: return "needs at least one edge"
    f = lambda x: x if x <= k else x + m
    new = renum(E, f)
    new += [(k + 1 + m, k + 1 + j) for j in range(m)]        # leaves on v
    new += [(0, n + m + j) for j in range(l)]                # leaves on u
    return norm(new)

def insert_leaf(E, g, v):
    """open a new slot g (numbers >= g move up one), put a leaf there, join it to the old node v"""
    if not is_graceful(E): return NOT_G
    n = size(E)
    if not (0 <= g <= n and 0 <= v < n): return "no such gap or node"
    over = sorted(length(e) for e in E if min(e) < g <= max(e))
    k = len(over)
    if over != list(range(n - k, n)): return "the edges over the gap are not exactly the %d longest" % k
    s = lambda x: x + 1 if x >= g else x
    if abs(s(v) - g) != n - k: return "the new edge would have length %d, it must have length %d" % (abs(s(v) - g), n - k)
    return norm(renum(E, s) + [(s(v), g)])

def remove_leaf(E, x):
    """delete the leaf numbered x and close its slot"""
    if not is_graceful(E): return NOT_G
    if size(E) < 2 or len(nbrs(E, x)) != 1: return "the node is not a leaf"
    d = abs(x - nbrs(E, x)[0])
    for e in E:
        if x in e: continue
        under = min(e) < x < max(e)
        if (length(e) > d) != under: return "edge %s: longer edges must be over the leaf and shorter ones must not" % (e,)
    return renum([e for e in E if x not in e], lambda y: y - 1 if y > x else y)

def clone(E, D):
    """copy every leaf of the set D beside itself, on the side away from its neighbour"""
    if not is_graceful(E): return NOT_G
    n = size(E)
    D = sorted(set(D))
    if n < 3 or not D or any(len(nbrs(E, p)) != 1 for p in D): return "D must be a set of leaves of a tree on 3+ nodes"
    par = {p: nbrs(E, p)[0] for p in D}
    for e in E:
        c = sum(min(e) < p < max(e) for p in D)
        r = sum(abs(p - par[p]) < length(e) for p in D)
        if c != r: return "D is not clean: edge %s has %d of D under it but %d shorter edges of D" % (e, c, r)
    order = []
    for x in range(n):
        if x in D: order += [(x, 1), (x, 0)] if par[x] > x else [(x, 0), (x, 1)]
        else: order.append((x, 0))
    pos = {key: i for i, key in enumerate(order)}
    new = [(pos[(a, 0)], pos[(b, 0)]) for a, b in E] + [(pos[(p, 1)], pos[(par[p], 0)]) for p in D]
    return norm(new)

def remove_two(E, x1, x2):
    """delete two leaves and close both slots (the two-leaf rule)"""
    if not is_graceful(E): return NOT_G
    if size(E) < 3 or x1 == x2 or any(len(nbrs(E, x)) != 1 for x in (x1, x2)): return "need two different leaves"
    d = {x: abs(x - nbrs(E, x)[0]) for x in (x1, x2)}
    d1, d2 = sorted(d.values())
    k = {length(e): (min(e) < x1 < max(e)) + (min(e) < x2 < max(e)) for e in E if x1 not in e and x2 not in e}
    if any(k[v] != 0 for v in k if v < d1): return "an edge shorter than both leaf edges has one of them under it"
    if any(k[v] != 2 for v in k if v > d2): return "an edge longer than both leaf edges does not have both under it"
    word = "".join(str(k[v]) for v in range(d1 + 1, d2))
    while word:
        if word.startswith("1"): word = word[1:]
        elif word.startswith("02"): word = word[2:]
        else: return "between the two lengths the counts are not made of blocks 1 and 02"
    lo, hi = sorted((x1, x2))
    return renum([e for e in E if x1 not in e and x2 not in e], lambda y: y - (y > lo) - (y > hi))

def jump(E, old, new):
    """move one edge to another place with the same length"""
    if not is_graceful(E): return NOT_G
    old, new = tuple(sorted(old)), tuple(sorted(new))
    if old not in norm(E): return "no such edge"
    if length(new) != length(old) or new[0] < 0 or new[1] >= size(E): return "the new place must have the same length"
    out = norm([e for e in norm(E) if e != old] + [new])
    return out if is_tree(out) else "the result is not a tree (both ends of the new edge lie in one piece)"

def transfer(E, u, v, moved):
    """re-hang one or two branches from u to v (Hrnciar and Haviar)"""
    if not is_graceful(E): return NOT_G
    if not (0 <= u < size(E) and 0 <= v < size(E)): return "no such node"
    if len(moved) not in (1, 2) or len(set(moved)) != len(moved) or u == v: return "move one branch, or two different ones"
    if not all(c in nbrs(E, u) for c in moved): return "every moved node must be a neighbour of u"
    if any(v in branch(E, c, u) for c in moved): return "v lies inside a moved branch"
    if len(moved) == 2 and moved[0] + moved[1] != u + v: return "two branches: the two numbers must add to u + v"
    if len(moved) == 1 and 2 * moved[0] != u + v: return "one branch: twice its number must be u + v"
    gone = [tuple(sorted((u, c))) for c in moved]
    return norm([e for e in norm(E) if e not in gone] + [(v, c) for c in moved])

def two_bracket_step(E):
    """move at most two edges so that the node numbered 0 gets one more neighbour (README section 33)"""
    if not is_graceful(E): return NOT_G
    n = size(E)
    P, _ = depths(E, 0)
    pi = {c: abs(c - P[c]) for c in P if c}
    free = [c for c in range(1, n) if P[c] != 0]
    if not free: return "every node is already joined to 0 (the star)"
    mu = free[0]
    a = next(c for c in pi if pi[c] == mu)
    x = next(c for c in pi if pi[c] == a)
    C = branch(E, x, P[x])
    out = [e for e in norm(E) if e != tuple(sorted((x, P[x])))] + [(0, a)]
    if not (x == a or a in C):
        m = min(C)
        out = [e for e in norm(out) if e != tuple(sorted((a, P[a])))] + [(m - mu, m)]
    return norm(out)

def loop_move(E, Z):
    """re-hang every node of Z straight onto the node numbered 0"""
    if not is_graceful(E): return NOT_G
    P, _ = depths(E, 0)
    Z = set(Z)
    if not Z or 0 in Z or not Z <= set(range(size(E))): return "Z must be a set of nodes other than 0"
    if {abs(z - P[z]) for z in Z} != Z: return "the edge lengths of Z (towards 0) must be exactly the numbers in Z"
    gone = [tuple(sorted((z, P[z]))) for z in Z]
    return norm([e for e in norm(E) if e not in gone] + [(0, z) for z in Z])

def gap_split(E, g, y, moved):
    """try: open slot g, put a new node there joined to y, hand it the edges from y to the nodes in moved"""
    if not is_graceful(E): return NOT_G
    n = size(E)
    if not (0 <= g <= n and 0 <= y < n) or not all(c in nbrs(E, y) for c in moved): return "no such gap or edges"
    s = lambda x: x + 1 if x >= g else x
    new = [(s(a), s(b)) for a, b in E]
    for c in moved:
        new.remove(next(t for t in new if set(t) == {s(y), s(c)}))
        new.append((g, s(c)))
    new = norm(new + [(g, s(y))])
    return new if is_graceful(new) else "the result is not graceful (two edges get the same length)"

def subdivide(E):
    """put a new node in the middle of every edge (Burzio and Ferrarese, Theorem 3)"""
    if not is_graceful(E): return NOT_G
    n = size(E)
    if n < 2: return "needs at least one edge"
    w = n - 1
    P, D = depths(E, w)
    node, mid = {w: 2 * n - 2}, {}
    for a in range(n - 1):
        low, high = 2 * a, 2 * n - 3 - 2 * a
        node[a], mid[a] = (high, low) if D[a] % 2 else (low, high)
    return norm([(node[x], mid[x]) for x in range(n - 1)] + [(mid[x], node[P[x]]) for x in range(n - 1)])

def double(E, choice):
    """every node f becomes a pair (2f, 2k-1-2f); edge number i of E is hung on the first (choice[i] = 0) or
    second (1) node of both pairs (Broersma and Hoede)"""
    if not is_graceful(E): return NOT_G
    k = size(E)
    E = norm(E)
    if len(choice) != len(E): return "one choice (0 or 1) for every edge"
    pair = lambda f: (2 * f, 2 * k - 1 - 2 * f)
    return norm([pair(f) for f in range(k)] + [(pair(a)[c], pair(b)[c]) for (a, b), c in zip(E, choice)])

# ---------------------------------------------------------------- two or more trees
def join(A, x, B, y):
    """one new edge from node x of the alpha-labelled A to node y of the graceful B (Kotzig; Chen, Lu, Yeh)"""
    k = boundary(A)
    if k is None: return "the first tree is not alpha-labelled"
    if not is_graceful(B): return "the second tree is not graceful"
    s, b = k + 1, size(B)
    if not (0 <= x < size(A) and 0 <= y < b): return "no such node"
    want = x + b - s if x <= k else x - s
    if y != want: return "with x = %d the second node must be numbered %d" % (x, want)
    newA = renum(A, lambda z: z if z <= k else z + b)
    newB = renum(B, lambda z: z + s)
    return norm(newA + newB + [(x if x <= k else x + b, y + s)])

def glue(A, u, B, v):
    """identify node u of the alpha-labelled A with node v of the graceful B (Huang, Kotzig, Rosa)"""
    k = boundary(A)
    if k is None: return "the first tree is not alpha-labelled"
    if not is_graceful(B): return "the second tree is not graceful"
    n = size(A)
    if u not in (0, k, k + 1, n - 1): return "u must be an end of a side: 0, %d, %d or %d" % (k, k + 1, n - 1)
    if v not in (0, size(B) - 1): return "v must be numbered 0 or %d" % (size(B) - 1)
    if u == k + 1: A, u = flip(A), n - 2 - k
    elif u == n - 1: A, u = flip(A), 0
    if u != boundary(A): A = flip_sides(A)
    k = boundary(A)
    if v != 0: B = flip(B)
    m = size(B) - 1
    return norm(renum(A, lambda z: z if z <= k else z + m) + renum(B, lambda z: z + k))

def copies(H, G, r):
    """a copy of G at every node of H, always by the same node r of G (Stanton, Zarnke)"""
    if not is_graceful(H): return "H is not graceful"
    if not is_graceful(G): return "G is not graceful"
    h, g = size(H), size(G)
    if not 0 <= r < g: return "no such node of G"
    _, D = depths(G, r)
    num = lambda a, i: g * i + a if D[a] % 2 == 0 else g * (h - 1 - i) + a
    new = [(num(a, i), num(b, i)) for i in range(h) for a, b in G]
    return norm(new + [(num(r, i), num(r, j)) for i, j in H])

def two_copies(G, v):
    """two copies of a graceful tree joined at the two copies of any node (Chen, Lu, Yeh, Theorem 3)"""
    if not is_graceful(G): return NOT_G
    n = size(G)
    if not 0 <= v < n: return "no such node"
    _, D = depths(G, 0)
    first = lambda a: a + n * (D[a] % 2)
    second = lambda a: a + n * (1 - D[a] % 2)
    return norm(renum(G, first) + renum(G, second) + [(first(v), second(v))])

def stack(pieces, order, cuts, new_edges=None):
    """the Stacking Lemma.  pieces: alpha-labelled trees; order: piece indices from lowest to highest;
    cuts: (i, u, j, w, level): join node u of piece i to node w of piece j, level = number of pieces below"""
    if any(boundary(P) is None for P in pieces): return "every piece must be alpha-labelled"
    K = len(pieces)
    if sorted(order) != list(range(K)) or len(cuts) != K - 1 or sorted(c[4] for c in cuts) != list(range(1, K)):
        return "k pieces need an order, k-1 new edges and the levels 1 .. k-1"
    if not all(0 <= u < size(pieces[i]) and 0 <= w < size(pieces[j]) for i, u, j, w, _ in cuts): return "no such node"
    T = {(i, z) for i, P in enumerate(pieces) for z in range(size(P))}
    adj = {t: [] for t in T}
    new = [((i, a), (i, b)) for i, P in enumerate(pieces) for a, b in P] + [((i, u), (j, w)) for i, u, j, w, _ in cuts]
    for s, t in new: adj[s].append(t); adj[t].append(s)
    colour, st = {(0, 0): 0}, [(0, 0)]
    while st:
        s = st.pop()
        for t in adj[s]:
            if t not in colour: colour[t] = 1 - colour[s]; st.append(t)
    if len(colour) != len(T): return "the new edges do not connect the pieces into one tree"
    place = {(i, z): z if z <= boundary(P) else size(P) - 1 - z for i, P in enumerate(pieces) for z in range(size(P))}
    count = [[sum(colour[(i, z)] == c for z in range(size(P))) for c in (0, 1)] for i, P in enumerate(pieces)]
    at = {p: h for h, p in enumerate(order)}
    for i, u, j, w, lev in cuts:
        (a, lo), (b, up) = sorted([(at[i], (i, u)), (at[j], (j, w))])
        a, b = a + 1, b + 1
        if not a <= lev < b: return "a level must lie between the two pieces of its edge"
        s = colour[lo]
        depth = count[lo[0]][s] - 1 - place[lo]
        L = depth + sum(count[order[h - 1]][s] for h in range(a + 1, lev + 1))
        R = place[up] + sum(count[order[h - 1]][1 - s] for h in range(lev + 1, b))
        if L != R: return "edge of level %d: %d on the left, %d on the right" % (lev, L, R)
    N = len(T)
    def num(t):
        i = t[0]
        q = place[t] + sum(count[order[h]][colour[t]] for h in range(at[i]))
        return q if colour[t] == 0 else N - 1 - q
    if new_edges is not None: new_edges += [(num((i, u)), num((j, w))) for i, u, j, w, _ in cuts]
    return norm([(num(s), num(t)) for s, t in new])

def twin_path2(E, x):
    """two copies of an alpha tree, the two copies of v = (k - x) joined by a path of 2 edges (Theorem 3.2)"""
    k = boundary(E)
    if k is None: return NOT_A
    n = size(E) - 1
    if not 0 <= x <= k: return "v must be numbered k - x with 0 <= x <= k"
    for i in range(1, x + 1):
        if nbrs(E, k + i) != [k]: return "the numbers %d .. %d must be leaves on the node numbered %d" % (k + 1, k + x, k)
    v = k - x
    f1 = {z: z if z <= k else z + n + 2 for z in range(n + 1)}
    f2 = {z: 2 * k + 1 - z if z <= k else n + 2 * k + 2 - z for z in range(n + 1)}
    mid = n + k + 2
    for i in range(1, x + 1): f1[k + i], f2[k + i] = mid - i, mid + i
    return norm(renum(E, f1.get) + renum(E, f2.get) + [(f1[v], mid), (mid, f2[v])])

def twin_path4(E):
    """two copies of an alpha tree, the two copies of the node k-1 joined by a path of 4 edges (Proposition 1)"""
    k = boundary(E)
    if k is None: return NOT_A
    n = size(E) - 1
    if k < 1 or n < 3: return "needs a node numbered k-1 and at least 3 edges"
    f1 = lambda z: z if z <= k else z + n + 4
    f2 = lambda z: 2 * k + 2 - z if z <= k else n + 2 * k + 3 - z
    path = [f1(k - 1), n + 3 + k, k + 1, n + 4 + k, f2(k - 1)]
    return norm(renum(E, f1) + renum(E, f2) + list(zip(path, path[1:])))

def leaves_everywhere(H, count):
    """leaves on every node of an alpha tree (Lapierre and McGuinness, Corollary 1.3).  count[a] = leaves on node a.
    The old numbers are kept (low side) or raised by the number of leaves (high side); the leaf numbers are found
    by search."""
    k = boundary(H)
    if k is None: return NOT_A
    n = size(H)
    X, Y = list(range(k + 1)), list(range(k + 1, n))
    if len(X) > len(Y): return "the side with the small numbers must not be the larger one (flip first)"
    if count[k] < 1: return "the node numbered %d needs at least one leaf" % k
    if any(count[a] < 2 or count[a] % 2 for a in range(n) if a != k): return "every other node needs a positive even number"
    if sum(count[a] for a in X) < 2 * len(Y): return "the low side needs at least %d leaves in all" % (2 * len(Y))
    M = sum(count[a] for a in range(n))
    f = lambda z: z if z <= k else z + M
    old = renum(H, f)
    lengths = set(map(length, old))
    free = set(range(n + M)) - {f(z) for z in range(n)}
    hang = [f(a) for a in range(n) for _ in range(count[a])]
    out = []
    def go(i, last):
        if i == len(hang): return True
        p = hang[i]
        for z in sorted(free):
            if i and hang[i - 1] == p and z < last: continue
            d = abs(z - p)
            if d in lengths: continue
            free.remove(z); lengths.add(d); out.append((p, z))
            if go(i + 1, z): return True
            free.add(z); lengths.remove(d); out.pop()
        return False
    return norm(old + out) if go(0, -1) else "no leaf numbers found"

# ---------------------------------------------------------------- tests
def graceful_labellings(shape):
    """every graceful labelling of the tree given as an edge list on nodes 0..n-1"""
    n = len(shape) + 1
    P, D = depths(shape, 0)
    order = sorted(P, key=lambda x: D[x])
    f, used, lens = {}, set(), set()
    def go(i):
        if i == n: yield norm([(f[a], f[b]) for a, b in shape]); return
        x = order[i]
        for z in range(n):
            if z in used: continue
            if i:
                d = abs(z - f[P[x]])
                if d in lens: continue
                lens.add(d)
            f[x] = z; used.add(z)
            yield from go(i + 1)
            used.discard(z)
            if i: lens.discard(d)
    yield from go(0)

def all_labelled(n):
    """every graceful labelled tree on n nodes: one edge of each length"""
    for starts in itertools.product(*[range(n - d) for d in range(1, n)]):
        E = [(a, a + d) for d, a in zip(range(1, n), starts)]
        if is_tree(E): yield norm(E)

def tests(top=7):
    rnd = random.Random(1)
    G = {n: list(all_labelled(n)) for n in range(1, top + 1)}
    A = {n: [E for E in G[n] if is_alpha(E)] for n in G}
    ran = {}
    def ok(name, out, alpha=False, nodes=None):
        if isinstance(out, str): return False
        assert is_graceful(out), (name, out)
        if alpha: assert is_alpha(out), (name, out)
        if nodes: assert size(out) == nodes, (name, out)
        ran[name] = ran.get(name, 0) + 1
        return True
    for n in range(2, top + 1):
        for E in G[n]:
            al = is_alpha(E)
            ok("flip", flip(E), alpha=al)
            assert flip(flip(E)) == E
            for v in (0, n - 1): assert ok("leaf_at_end", leaf_at_end(E, v), nodes=n + 1)
            if al:
                assert ok("flip_sides", flip_sides(E), alpha=True) and flip_sides(flip_sides(E)) == E
                for l, m in ((2, 0), (0, 2), (2, 1)):
                    assert ok("leaves_at_gap", leaves_at_gap(E, l, m), alpha=True, nodes=n + l + m)
                for x in range(n):
                    if not isinstance(twin_path2(E, x), str): ok("twin_path2", twin_path2(E, x), True, 2 * n + 1)
                if not isinstance(twin_path4(E), str): ok("twin_path4", twin_path4(E), True, 2 * n + 3)
            # insert / remove: the rule must agree exactly with "open a slot and test"
            for g in range(n + 1):
                for v in range(n):
                    s = lambda x: x + 1 if x >= g else x
                    brute = norm(renum(E, s) + [(s(v), g)])
                    out = insert_leaf(E, g, v)
                    assert is_graceful(brute) == (not isinstance(out, str)), (E, g, v)
                    if ok("insert_leaf", out): assert remove_leaf(out, g) == E
            lv = [x for x in range(n) if len(nbrs(E, x)) == 1]
            if n >= 3:
                for x in lv:
                    brute = renum([e for e in E if x not in e], lambda y: y - 1 if y > x else y)
                    assert is_graceful(brute) == ok("remove_leaf", remove_leaf(E, x)), (E, x)
            if n >= 4:
                for x1, x2 in itertools.combinations(lv, 2):
                    lo, hi = x1, x2
                    rest = [e for e in E if x1 not in e and x2 not in e]
                    if len(rest) != n - 3: continue
                    brute = renum(rest, lambda y: y - (y > lo) - (y > hi))
                    assert is_graceful(brute) == ok("remove_two", remove_two(E, x1, x2)), (E, x1, x2)
            if n >= 3:
                for r in (1, 2):
                    for D in itertools.combinations(lv, r):
                        ok("clone", clone(E, D), nodes=n + r)
            for e in E:
                for a in range(n - length(e)):
                    ok("jump", jump(E, e, (a, a + length(e))), nodes=n)
            for u in range(n):
                for v in range(n):
                    for r in (1, 2):
                        for moved in itertools.combinations(nbrs(E, u), r):
                            ok("transfer", transfer(E, u, v, list(moved)), nodes=n)
            out = two_bracket_step(E)
            if ok("two_bracket_step", out, nodes=n): assert len(nbrs(out, 0)) > len(nbrs(E, 0))
            else: assert len(nbrs(E, 0)) == n - 1
            for r in range(1, n):
                for Z in itertools.combinations(range(1, n), r):
                    ok("loop_move", loop_move(E, Z), nodes=n)
            for g in range(n + 1):
                for y in range(n):
                    ok("gap_split", gap_split(E, g, y, nbrs(E, y)[:1]), nodes=n + 1)
            assert ok("subdivide", subdivide(E), nodes=2 * n - 1)
            for c in itertools.product((0, 1), repeat=n - 1):
                assert ok("double", double(E, c), nodes=2 * n)
            for v in range(n):
                assert ok("two_copies", two_copies(E, v), alpha=True, nodes=2 * n)
    # two trees
    for a in range(2, 6):
        for b in range(1, 6):
            for P in A[a]:
                for Q in G[b]:
                    for x in range(a):
                        for y in range(b):
                            ok("join", join(P, x, Q, y), alpha=None, nodes=a + b)
                            if b > 1 and ok("glue", glue(P, x, Q, y), nodes=a + b - 1) and is_alpha(Q):
                                assert is_alpha(glue(P, x, Q, y))
    for h in range(1, 5):
        for g in range(1, 5):
            for H in G[h]:
                for Q in G[g]:
                    for r in range(g): assert ok("copies", copies(H, Q, r), nodes=h * g)
    # stacking: random pieces, orders, new edges and levels
    for _ in range(400000):
        K = rnd.choice((2, 2, 3))
        P = [rnd.choice(A[rnd.randint(2, 5)]) for _ in range(K)]
        order = rnd.sample(range(K), K)
        ends = [(0, 1)] if K == 2 else rnd.choice([[(0, 1), (1, 2)], [(0, 1), (0, 2)], [(0, 2), (1, 2)]])
        levels = rnd.sample(range(1, K), K - 1)
        cuts = [(i, rnd.randrange(size(P[i])), j, rnd.randrange(size(P[j])), lv) for (i, j), lv in zip(ends, levels)]
        ok("stack%d" % K, stack(P, order, cuts), alpha=True)
    # leaves on every node
    for h in (2, 3):
        for H in A[h]:
            k = boundary(H)
            for count in itertools.product((1, 2, 4), repeat=h):
                out = leaves_everywhere(H, count)
                if not ok("leaves_everywhere", out): assert out != "no leaf numbers found", (H, count)
    for name in sorted(ran): print("%-20s %8d outputs, all graceful" % (name, ran[name]))

if __name__ == "__main__":
    tests(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
