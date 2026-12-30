"""Reader B's own check of notes/proofs/paths_B_30dec.md (Lemma A and its corollary).
Everything is judged from the definitions.  Controls (deliberately wrong versions) must fail."""
import itertools, random, sys
from collections import Counter

# ---------- trees ----------
def adj(n, E):
    a = [[] for _ in range(n)]
    for x, y in E:
        a[x].append(y); a[y].append(x)
    return a

def colours(n, E):
    a = adj(n, E); c = [None]*n; c[0] = 0; st = [0]
    while st:
        x = st.pop()
        for y in a[x]:
            if c[y] is None:
                c[y] = 1-c[x]; st.append(y)
    assert None not in c
    return c

def is_gracious(n, E, f, k, c, up):
    m = len(E)
    assert n == m+1
    if Counter(v % k for v in f) != Counter(i % k for i in range(m+1)):
        return False
    L = Counter()
    for x, y in E:
        assert c[x] != c[y]
        t, b = (x, y) if c[x] == up else (y, x)
        L[(f[t]-f[b]) % k] += 1
    return L == Counter(i % k for i in range(1, m+1))

def labellings(n, E, k, c, up, rng, want=3):
    m = len(E); a = adj(n, E)
    order = [0]; par = {0: None}
    for x in order:
        for y in a[x]:
            if y not in par:
                par[y] = x; order.append(y)
    nc = Counter(i % k for i in range(m+1)); ec = Counter(i % k for i in range(1, m+1))
    f = [None]*n; out = []
    def go(i):
        if i == n:
            out.append(f[:]); return len(out) >= want
        x = order[i]; p = par[x]
        vals = list(range(k)); rng.shuffle(vals)
        for v in vals:
            if not nc[v]: continue
            if p is None:
                d = None
            else:
                d = (v-f[p]) % k if c[x] == up else (f[p]-v) % k
                if not ec[d]: continue
            nc[v] -= 1
            if d is not None: ec[d] -= 1
            f[x] = v
            r = go(i+1)
            nc[v] += 1
            if d is not None: ec[d] += 1
            if r: return True
        return False
    go(0)
    return out

def random_tree(n, rng):
    return [(rng.randrange(i), i) for i in range(1, n)]

def all_trees(n):               # every labelled recursive tree: covers every shape
    for ps in itertools.product(*[range(i) for i in range(1, n)]):
        yield [(p, i+1) for i, p in enumerate(ps)]

# ---------- the walk of section 1 ----------
def walk(k):
    c = []
    for i in range(k):
        c += [i % k, (-i) % k]
    return c                    # even positions: upper colour; odd: lower

def insert(n, E, f, col, up, e, k, mode="ok"):
    """put 2k nodes into edge e, oriented (u, v)"""
    u, v = e
    cyc = walk(k)
    if mode == "naive":                       # control: walk 0,1,2,...
        cyc = [i % k for i in range(2*k)]
    parity = 0 if col[u] == up else 1
    if mode == "anycolour": parity = 1-parity     # remark in section 2: the other place works too
    x = f[u] % k
    if mode == "wrongstart": x = (x+1) % k        # control: start where the walk does not have f(u)
    p = next((j for j in range(parity, 2*k, 2) if cyc[j] == x), None)
    if p is None: return None
    new = [cyc[(p+t) % (2*k)] for t in range(1, 2*k+1)]
    if mode == "changed":                     # control: one new number changed
        new[k // 2] = (new[k // 2]+1) % k
    E2 = [x for x in E if set(x) != {u, v}]
    chain = [u]+list(range(n, n+2*k))+[v]
    E2 += list(zip(chain, chain[1:]))
    return n+2*k, E2, f+new

def whole_trees(mode, ks, rng, exhaustive_to, extra):
    done = bad = 0
    for k in ks:
        trees = [(n, E) for n in range(2, exhaustive_to+1) for E in all_trees(n)]
        trees += [(n, random_tree(n, rng)) for n in (7, 8, 9, 10, 11) for _ in range(extra)]
        for n, E in trees:
            c = colours(n, E)
            for up in (0, 1):
                for f in labellings(n, E, k, c, up, rng):
                    assert is_gracious(n, E, f, k, c, up)
                    for x, y in E:
                        for e in ((x, y), (y, x)):
                            r = insert(n, E, f, c, up, e, k, mode)
                            done += 1
                            if r is None: bad += 1; continue
                            n2, E2, f2 = r
                            c2 = colours(n2, E2)
                            # keep the same colour class upper: node 0 is old
                            c2 = [z ^ c2[0] ^ c[0] for z in c2]
                            assert all(c2[i] == c[i] for i in range(n))
                            if not is_gracious(n2, E2, f2, k, c2, up): bad += 1
    return done, bad

# ---------- sums ----------
def sum_cycle_ok(cyc, els, add):
    N = len(cyc)
    two = Counter({e: 2 for e in els})
    return Counter(cyc) == two and Counter(add(cyc[i], cyc[(i+1) % N]) for i in range(N)) == two

def zk_cycle(k):
    return [i for i in range(k) for _ in (0, 1)]

Z2Z4 = [(int(s[0]), int(s[1])) for s in "00 00 01 01 02 10 02 11 03 10 13 13 12 12 03 11".split()]
Z222 = [int(s, 2) for s in "000 000 001 001 010 100 010 101 100 110 011 110 101 111 011 111".split()]
G24 = [(a, b) for a in range(2) for b in range(4)]
add24 = lambda x, y: ((x[0]+y[0]) % 2, (x[1]+y[1]) % 4)
add222 = lambda x, y: x ^ y

def is_cordial(n, E, f, els, add):
    for C in (Counter(f), Counter(add(f[x], f[y]) for x, y in E)):
        v = [C[e] for e in els]
        if max(v)-min(v) > 1: return False
    return True

def cordial_insert(els, add, cyc, rng, ntrees, mode="ok"):
    done = bad = 0
    N = len(cyc)
    while done < ntrees:
        n = rng.randrange(2, 12); E = random_tree(n, rng)
        for _ in range(20000):
            f = [rng.choice(els) for _ in range(n)]
            if is_cordial(n, E, f, els, add): break
        else:
            continue
        u, v = rng.choice(E)
        if rng.random() < .5: u, v = v, u
        p = rng.choice([j for j in range(N) if cyc[j] == f[u]])
        new = [cyc[(p+t) % N] for t in range(1, N+1)]
        if mode == "changed":
            new[N//2] = els[(els.index(new[N//2])+1) % len(els)]
            new[N//2+2] = new[N//2]
        chain = [u]+list(range(n, n+N))+[v]
        E2 = [x for x in E if set(x) != {u, v}]+list(zip(chain, chain[1:]))
        done += 1
        if not is_cordial(n+N, E2, f+new, els, add): bad += 1
    return done, bad

# ---------- the corollary's surgery ----------
def shape(n, E):
    a = adj(n, E)
    def code(x, p): return "(" + "".join(sorted(code(y, x) for y in a[x] if y != p)) + ")"
    return min(code(r, None) for r in range(n))

def bare_run(n, E, L):
    a = adj(n, E)
    def ext(path):
        if len(path) == L: return path
        for y in a[path[-1]]:
            if y not in path and len(a[y]) == 2:
                r = ext(path+[y])
                if r: return r
    for x in range(n):
        if len(a[x]) == 2:
            r = ext([x])
            if r: return r

def surgery(rng, count):
    done = 0
    for _ in range(count):
        k = rng.randrange(1, 6)
        n = rng.randrange(2, 8); E = random_tree(n, rng)
        # build a tree with a long run by subdividing one edge, then add more at random
        u, v = rng.choice(E)
        extra = 2*k+rng.randrange(3)
        chain = [u]+list(range(n, n+extra))+[v]
        E2 = [x for x in E if x != (u, v)]+list(zip(chain, chain[1:]))
        n2 = n+extra
        P = bare_run(n2, E2, 2*k)
        assert P
        a = adj(n2, E2)
        (x,) = [y for y in a[P[0]] if y != P[1]]
        (y,) = [z for z in a[P[-1]] if z != P[-2]]
        assert x != y and x not in P and y not in P
        keep = [z for z in range(n2) if z not in P]
        r = {z: i for i, z in enumerate(keep)}
        E3 = [(r[s], r[t]) for s, t in E2 if s not in P and t not in P]+[(r[x], r[y])]
        assert len(E3) == len(keep)-1 and len(keep) >= 2
        colours(len(keep), E3)                     # connected
        nn = len(keep); ch = [r[x]]+list(range(nn, nn+2*k))+[r[y]]
        E4 = E3[:-1]+list(zip(ch, ch[1:]))
        assert shape(nn+2*k, E4) == shape(n2, E2)
        done += 1
    return done

def main():
    rng = random.Random(30122026)
    fail = []
    def report(name, ok):
        print(("ok    " if ok else "FAIL  ")+name, flush=True)
        if not ok: fail.append(name)

    ok = True
    for k in range(1, 401):
        w = walk(k)
        ok &= Counter(w[0::2]) == Counter(range(k)) and Counter(w[1::2]) == Counter(range(k))
        lengths = Counter((w[j]-w[(j+1) % (2*k)]) % k if j % 2 == 0 else (w[(j+1) % (2*k)]-w[j]) % k
                          for j in range(2*k))
        ok &= lengths == Counter({d: 2 for d in range(k)})
    report("walk: each remainder once per colour, each length twice, k=1..400", ok)

    d, b = whole_trees("ok", range(1, 13), rng, 5, 6)
    report(f"insertion into whole trees, k=1..12: {d} insertions, {b} bad", b == 0 and d > 10000)
    for mode, ks in (("changed", (2, 3, 4, 5, 7)), ("wrongstart", (3, 4, 5, 7)), ("naive", (3, 4, 5, 7))):
        d, b = whole_trees(mode, ks, rng, 4, 2)
        report(f"control '{mode}' is rejected: {b} of {d} bad", b > (d-1 if mode == "changed" else 0))

    d, b = whole_trees("anycolour", (2, 3, 4, 5, 7), rng, 4, 2)
    report(f"remark: starting at the other colour's place also works: {d} insertions, {b} bad", b == 0)

    ok = all(sum_cycle_ok(zk_cycle(k), range(k), lambda x, y, k=k: (x+y) % k) for k in range(1, 401))
    report("sum walk 0,0,1,1,... in Z_k, k=1..400", ok)
    report("16-cycle in Z2xZ4", sum_cycle_ok(Z2Z4, G24, add24))
    report("16-cycle in Z2^3", sum_cycle_ok(Z222, range(8), add222))
    bad = Z222[:]; bad[1], bad[5] = bad[5], bad[1]
    report("control: swapped entries in the Z2^3 cycle rejected", not sum_cycle_ok(bad, range(8), add222))
    report("control: Z_k walk for k=8 rejected in Z2^3", not sum_cycle_ok(zk_cycle(8), range(8), add222))

    groups = [(f"Z{k}", list(range(k)), lambda x, y, k=k: (x+y) % k, zk_cycle(k)) for k in range(2, 10)]
    groups += [("Z2xZ4", G24, add24, Z2Z4), ("Z2^3", list(range(8)), add222, Z222)]
    for name, els, add, cyc in groups:
        d, b = cordial_insert(els, add, cyc, rng, 200)
        report(f"cordial trees {name}: {d} insertions, {b} bad", b == 0)
    d, b = cordial_insert(list(range(8)), add222, Z222, rng, 200, "changed")
    report(f"control: changed numbers in cordial insertion, {b} of {d} bad", b > 0)

    report(f"corollary surgery: {surgery(rng, 3000)} trees contracted and rebuilt", True)
    print("ALL PASS" if not fail else f"{len(fail)} FAILED")
    sys.exit(bool(fail))

main()
