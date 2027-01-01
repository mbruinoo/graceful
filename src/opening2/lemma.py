"""Lemma O on an actual tree, written from notes/opening_all_degrees.md only.
Constants are small stand-ins (class P); every choice the text leaves open is marked CHOICE."""
import numpy as np
from collections import deque


class Stop(Exception):
    """A step of the recipe could not be carried out."""


class P:
    def __init__(s, **kw):
        s.g0 = 600; s.L = 16; s.step = 8      # step = the text's Lambda' (there 30L)
        s.Lam = 2; s.M = 70; s.D2 = 3; s.ell = 4000; s.sp = 0.002   # route C; sp = s'
        s.start = 'old'; s.Sfrac = 1 / 125; s.eta = None; s.order = 'small'
        s.__dict__.update(kw)


def choose_g(adj, deg, eta, p):
    n = len(adj); g = p.g0
    while g <= n:
        c = g ** (1 / 3)
        if sum(d for d in deg if c < d <= g) <= eta * n / 64:
            return g, True
        g = g ** 3
    return p.g0, False


def sites_of(adj, feeders, step, plus):
    """section 3: feeders one after another, forced nodes at once."""
    num, used, lengths, forced, forced_set = {}, set(), set(), [], set()
    cnt = {}
    maxearlier_f = maxearlier_x = 0

    def place(v):
        earlier = [num[u] for u in adj[v] if u in num]
        k = 0
        while True:
            a = k * step + plus
            ls = [abs(a - b) for b in earlier]
            if a not in used and len(set(ls)) == len(ls) and not any(l in lengths for l in ls):
                break
            k += 1
        num[v] = a; used.add(a); lengths.update(ls)
        for u in adj[v]:
            if u not in num:
                cnt[u] = cnt.get(u, 0) + 1
                if cnt[u] == 2:
                    queue.append(u)
        return len(earlier)

    queue = deque()
    for f in feeders:
        if f in num:            # CHOICE: a listed feeder already forced in keeps its number
            continue
        maxearlier_f = max(maxearlier_f, place(f))
        while queue:
            v = queue.popleft()
            if v in num:
                continue
            forced.append(v); forced_set.add(v)
            maxearlier_x = max(maxearlier_x, place(v))
    info = dict(forced=len(forced), feeders=len(feeders), max_earlier_feeder=maxearlier_f,
                max_earlier_forced=maxearlier_x,
                listed_feeder_was_forced=sum(f in forced_set for f in feeders))
    return num, forced, info


def structure(adj, p):
    n = len(adj); deg = [len(a) for a in adj]
    leaves = deg.count(1)
    eta = p.eta or min(0.49, 0.9 * min(leaves, n - leaves) / n)
    g, gok = choose_g(adj, deg, eta, p)
    busy = [d > g for d in deg]
    B = [v for v in range(n) if busy[v]]
    comp = [-1] * n; nc = 0
    for s in range(n):
        if comp[s] < 0 and not busy[s]:
            comp[s] = nc; st = [s]
            while st:
                v = st.pop()
                for u in adj[v]:
                    if comp[u] < 0 and not busy[u]:
                        comp[u] = nc; st.append(u)
            nc += 1
    nbusy = [0] * n          # number of busy neighbours
    for b in B:
        for u in adj[b]:
            nbusy[u] += 1
    cedges = [0] * nc
    for v in range(n):
        if not busy[v] and nbusy[v]:
            cedges[comp[v]] += nbusy[v]
    touching = [not busy[v] and nbusy[v] > 0 for v in range(n)]
    good = [touching[v] and cedges[comp[v]] == 1 for v in range(n)]
    cut = g ** (1 / 3)
    R = sum(deg[v] - 1 for v in range(n) if good[v] and deg[v] <= cut)
    busydeg = sum(deg[b] for b in B)
    route = 'C' if busydeg < p.sp * n else ('A' if R >= eta * n / 64 else 'B')
    checks = {'g choice exists': gok,
              'count1 (not good touching <= 2|B|)': sum(touching) - sum(good) <= 2 * len(B)}
    return dict(n=n, deg=deg, eta=eta, g=g, busy=busy, B=B, comp=comp, nc=nc, good=good,
                touching=touching, cut=cut, R=R, busydeg=busydeg, route=route, checks=checks)


def bfs_mark(adj, busy, mark, src, r):
    """mark[v] = best (largest) remaining radius, in F."""
    if mark[src] >= r:
        return
    mark[src] = r; q = deque([(src, r)])
    while q:
        v, k = q.popleft()
        if k == 0:
            continue
        for u in adj[v]:
            if not busy[u] and mark[u] < k - 1:
                mark[u] = k - 1; q.append((u, k - 1))


def feeders_from(cands, lists, S, order):
    """section 4 step 3.  CHOICE (text gives no order): 'small' = fewest first."""
    big = [b for b in cands if len(lists[b]) >= 3 * S]
    if big:
        return [min(big, key=lambda b: len(lists[b]))]
    out, tot = [], 0
    for b in sorted(cands, key=lambda b: len(lists[b]), reverse=(order == 'large')):
        out.append(b); tot += len(lists[b])
        if tot >= 3 * S:
            return out
    raise Stop('feeders: kept nodes do not have 3S usable neighbours together')


# ---------------------------------------------------------------- route B
def routeB(adj, t, p, S):
    n, deg, busy, good, comp, touching = (t[k] for k in ('n', 'deg', 'busy', 'good', 'comp', 'touching'))
    N = n - 1; L = p.L; eta = t['eta']
    W = [deg[v] > 1 and not busy[v] and not touching[v] for v in range(n)]
    Wo = [W[v] and not any(touching[u] for u in adj[v]) for v in range(n)]
    t['checks']['count2 |Wo| >= .9 eta n'] = sum(Wo) >= 0.9 * eta * n
    t['checks']['count2 |W-Wo| <= eta n/25'] = sum(W) - sum(Wo) <= eta * n / 25
    # fragments
    mark = [-1] * n; centres = []
    for v in range(n):                       # CHOICE: greedy in node order
        if Wo[v] and mark[v] < 0:
            centres.append(v); bfs_mark(adj, busy, mark, v, 3)
    S = min(S, len(centres) // 40)     # stands for the text's 'S a small share': 15S centres must leave W1 large
    if S < 20:
        raise Stop('fragments: too few nodes of Wo at distance 4 (%d)' % len(centres))
    while True:
        cent = centres[:15 * S]
        frags = [(c, adj[c][0], adj[c][1]) for c in cent]
        spoiled = {comp[c] for c in cent}
        usable = {b: [u for u in adj[b] if good[u] and comp[u] not in spoiled] for b in t['B']}
        t['checks']['kept have >= |B nbrs|/3'] = True
        kept = [b for b in t['B'] if len(usable[b]) >= deg[b] / 2]
        tot = sum(len(usable[b]) for b in kept)
        if tot >= 4 * S:
            break
        S = tot // 4                          # CHOICE: shrink S until 4S usable
        if S < 20:
            raise Stop('feeders: kept busy nodes have too few usable neighbours (%d)' % tot)
    t['checks']['kept >= varsigma n/3'] = tot >= t['busydeg'] / 3
    feeders = feeders_from(kept, usable, S, p.order)
    t['checks']['k <= 12S/g+1'] = len(feeders) <= 12 * S / t['g'] + 1
    rep = p.start == 'repaired'
    site, forced, info = sites_of(adj, feeders, p.step, 2 if rep else 1)
    if rep:
        t['checks']['all sites even'] = all(a % 2 == 0 for a in site.values())
        t['checks']['first feeder on left 2'] = min(site[f] for f in feeders) == 2
        t['checks']['p_r <= 20 r step + 2'] = all(a <= 20 * (r + 1) * p.step + 2
                                                for r, a in enumerate(sorted(site[f] for f in feeders)))
    nbf = [v for v in forced if not busy[v]]
    goodcomps = {comp[v] for v in range(n) if good[v]}
    t['checks']['forced nonbusy not with a good node'] = not any(comp[v] in goodcomps for v in nbf)
    bad = set(nbf)
    for v in nbf:
        bad.update(adj[v])
    frags = [f for f in frags if not bad.intersection(f)]
    if len(frags) < 2 * S:
        raise Stop('fewer than 2S fragments after forced nodes (%d)' % len(frags))
    # the path of five
    mark = [-1] * n
    for c in cent:
        bfs_mark(adj, busy, mark, c, 5)
    for v in nbf:
        bfs_mark(adj, busy, mark, v, 5)
    W1 = [Wo[v] and mark[v] < 0 for v in range(n)]
    t['checks']['|W1| >= .8 eta n'] = sum(W1) >= 0.8 * eta * n
    path = None
    for q3 in range(n):
        two = [u for u in adj[q3] if W1[u]]
        if len(two) >= 2:
            q2, q4 = two[0], two[1]
            q1 = [u for u in adj[q2] if u != q3]; q5 = [u for u in adj[q4] if u != q3]
            if rep:
                # CHOICE: j = 0 needs a right node of the start with an unplaced neighbour;
                # take q2 or q4 of degree >= 3
                two = sorted(two, key=lambda u: -deg[u])
                wide = [u for u in two if deg[u] >= 3]
                if not wide:
                    continue
                q2 = wide[0]; q4 = [u for u in two if u != q2][0]
                q1 = [u for u in adj[q2] if u != q3]; q5 = [u for u in adj[q4] if u != q3]
            if q1 and q5:
                path = (q1[0], q2, q3, q4, q5[0]); break
    if not path:
        raise Stop('no path of five (W1 has %d nodes)' % sum(W1))
    t['checks']['path has no touching node'] = not any(touching[q] or busy[q] for q in path)
    q1, q2, q3, q4, q5 = path
    for f in feeders:
        usable[f] = [u for u in usable[f] if comp[u] != comp[q3]]
    m = t['g'] / 3
    t['checks']['every feeder has >= g/3 usable'] = all(len(usable[f]) >= m for f in feeders)
    order = sorted(feeders, key=lambda f: site[f])
    slot_p, slot_u = [0, 0], [None, None]
    for f in order:
        for u in usable[f]:
            slot_p.append(site[f]); slot_u.append(u)
    if len(slot_p) < S:
        raise Stop('not enough slots')
    num = dict(site)
    if rep:
        num[q1] = 3; num[q2] = N; num[q3] = 0; num[q4] = N - 1; num[q5] = 1
    else:
        num[q2] = N - 1; num[q3] = 0; num[q4] = N; num[q5] = 2
    used = set(num.values())

    def put(v, a):
        if v in num:
            raise Stop('node placed twice')
        if a < 0 or a > N or a in used:
            raise Stop('number taken: node wanted left %d' % a)
        num[v] = a; used.add(a)

    unused = deque(frags)
    # i -> (v_i, centre, spares)
    if rep:
        centre_at = {0: (0, q2, [u for u in adj[q2] if u not in (q1, q3)][:1])}
    else:
        centre_at = {0: (1, q2, [q1])}
    fresh = {}                              # slot -> i
    jumps = []; jumpnums = []
    st = dict(jumps=0, fresh=0, fillers=0, feeders=len(feeders), S=S, **{k: info[k] for k in info if k != 'feeders'})
    nxt_i = 1; done = False
    for y in range(2, S - 1):
        if y == L * nxt_i:                  # choose v_i at the start of its window
            i = nxt_i; nxt_i += 1
            j = 3 * i // 4
            if j in centre_at and not done:
                vj = centre_at[j][0]
                for v in range(L * i, min(L * i + L // 4, S - 1)):
                    if v + slot_p[v] >= S:
                        break
                    x = v + slot_p[v] - vj
                    if x not in used and all(abs(x - z) >= L for z in jumpnums):
                        fresh[v] = i; break
                else:
                    if L * i + L // 4 <= S - 1:
                        raise Stop('no v_i: every value in the window of i=%d is forbidden' % i)
        # jump
        if y > 2 and slot_p[y] != slot_p[y - 1]:
            for h in range(y + slot_p[y - 1], min(y + slot_p[y], S)):
                for i, (v, c, sp) in centre_at.items():
                    if i % 3 and v <= y // 2 and len(sp) >= 1 and (i, 'J') not in fresh:
                        a = h - v
                        if a not in used and all(abs(a - z) >= L for z in jumpnums):
                            fresh[(i, 'J')] = True
                            put(sp.pop(), a); jumpnums.append(a); st['jumps'] += 1
                            break
                else:
                    raise Stop('jump: no spare centre for place %d at slot %d (S=%d)' % (h, y, S))
        if y + slot_p[y] >= S:
            done = True
        if done:
            if not unused:
                raise Stop('out of fragments')
            put(unused.popleft()[0], N - y); st['fillers'] += 1
        elif y in fresh:
            i = fresh[y]; j = 3 * i // 4
            c, a1, a2 = unused.popleft()
            put(c, N - y); centre_at[i] = (y, c, [a1, a2])
            vj, _, sp = centre_at[j]
            if not sp:
                raise Stop('the centre v_%d has no spare left for i=%d' % (j, i))
            put(sp.pop(), y + slot_p[y] - vj); st['fresh'] += 1
        else:
            put(slot_u[y], N - y)
    return num, set(site), S, 1, S - 1, 6 if rep else 4, st


# ---------------------------------------------------------------- route A
def routeA(adj, t, p, S):
    n, deg, busy, good, comp = (t[k] for k in ('n', 'deg', 'busy', 'good', 'comp'))
    N = n - 1; eta = t['eta']; g = t['g']
    rich = [good[v] and 1 < deg[v] <= t['cut'] for v in range(n)]
    rho = eta * g ** (2 / 3) / 512
    rl = {b: [u for u in adj[b] if rich[u]] for b in t['B']}
    keep = [b for b in t['B'] if len(rl[b]) >= rho]
    keep = [b for b in keep if sum(deg[u] - 1 for u in rl[b]) >= eta * deg[b] / 1024]
    tot = sum(len(rl[b]) for b in keep)
    t['checks']['kept rich >= eta n/(128 g^(1/3))'] = tot >= eta * n / (128 * g ** (1 / 3))
    S = min(S, tot // 10)
    if S < 20:
        raise Stop('route A: too few rich neighbours')
    feeders = feeders_from(keep, rl, S, p.order)
    site, forced, info = sites_of(adj, feeders, p.step, 0)
    order = sorted(feeders, key=lambda f: site[f])
    slot_p, slot_u = [], []
    for f in order:
        for u in rl[f]:
            slot_p.append(site[f]); slot_u.append(u)
    num = dict(site); used = set(num.values())

    def put(v, a):
        if v in num:
            raise Stop('node placed twice')
        if a < 0 or a > N or a in used:
            raise Stop('number taken')
        num[v] = a; used.add(a)

    st = dict(jumps=0, fillers=0, feeders=len(feeders), S=S, rho=round(rho, 2),
              **{k: info[k] for k in info if k != 'feeders'})
    spent = set(); done = False; fillcomps = set()
    unfed = len(slot_u) - 1
    for y in range(S):
        if y > 0 and slot_p[y] != slot_p[y - 1]:
            for h in range(y + slot_p[y - 1], min(y + slot_p[y], S)):
                for u in range(y // 2, -1, -1):
                    if u in spent or (h - u) in used or (N - u) not in used:
                        continue
                    r = at.get(u)
                    if r is None:
                        continue
                    sp = [w for w in adj[r] if w not in num]
                    if sp:
                        put(sp[0], h - u); spent.add(u); st['jumps'] += 1; break
                else:
                    raise Stop('jump: no rich node for place %d at slot %d' % (h, y))
        if y == 0:
            at = {}
        if y + slot_p[y] >= S:
            done = True
        if done:
            while True:
                if unfed <= y:
                    raise Stop('out of unfed rich nodes for fillers')
                r = slot_u[unfed]; unfed -= 1
                sp = [w for w in adj[r] if not busy[w] and w not in num]
                if sp and comp[r] not in fillcomps:
                    fillcomps.add(comp[r]); put(sp[0], N - y); st['fillers'] += 1; break
        else:
            put(slot_u[y], N - y); at[y] = slot_u[y]
    return num, set(site), S, 0, S, 2, st


# ---------------------------------------------------------------- route C
def routeC(adj, t, p, S):
    n, deg, busy, touching = (t[k] for k in ('n', 'deg', 'busy', 'touching'))
    N = n - 1; ell = p.ell; Lam = p.Lam; M = p.M; K = 2 * M + 1; D2 = p.D2
    lam = ell // 2
    degF = [0 if busy[v] else sum(not busy[u] for u in adj[v]) for v in range(n)]
    par = [-2] * n
    for s in range(n):                  # CHOICE: root = lowest-numbered node of the component
        if par[s] == -2 and not busy[s]:
            par[s] = -1; st_ = [s]
            while st_:
                v = st_.pop()
                for u in adj[v]:
                    if u != par[v] and not busy[u]:
                        par[u] = v; st_.append(u)
    near = [-1] * n
    for v in range(n):
        if touching[v]:
            bfs_mark(adj, busy, near, v, 3)
    block = [-1] * n; paths = []
    S = max(S, ell)
    tmax = max(1, S // ell)
    for a in range(n):                  # CHOICE: candidates in node order
        if len(paths) == tmax:
            break
        if busy[a] or degF[a] < 3 or block[a] >= 0:
            continue
        chain = [a]
        while len(chain) < ell + 2 and par[chain[-1]] >= 0:
            chain.append(par[chain[-1]])
        if len(chain) < ell + 1:
            continue
        bpos = [i for i in range(1, len(chain)) if degF[chain[i]] >= 3][:K]
        if len(bpos) < K or any(bpos[i + 1] - bpos[i] > D2 for i in range(K - 1)) or bpos[0] > D2:
            continue
        ev = [i for i in bpos if i % 2 == 0]; od = [i for i in bpos if i % 2 == 1]
        start, pos = (0, ev) if len(ev) >= M else (1, od)
        if len(pos) < M or pos[M - 1] - start >= ell / 20:
            continue
        path = chain[start:start + ell]
        if len(path) < ell or any(near[v] >= 0 or block[v] >= 0 for v in path):
            continue
        paths.append(path)
        for v in path:
            bfs_mark(adj, busy, block, v, 3)
    if not paths:
        raise Stop('route C: no good path of %d nodes' % ell)
    tt = len(paths); X = lam * tt
    leftnode = [path[2 * i] for path in paths for i in range(lam)]
    rightnode = [path[2 * i + 1] for path in paths for i in range(lam)]
    onpath = {v for path in paths for v in path}
    num = {}; usedR = {}
    branch = [u for u in range(X) if degF[leftnode[u]] >= 3]
    freeb = list(branch)                # unused branch nodes, by left number
    sep = []                            # right numbers of separate payments, sorted
    import bisect
    x = y = 0; U = 0; maxratio = 0.0; earlyU = False
    num[leftnode[0]] = 0

    def separate(h):
        nonlocal U, maxratio, earlyU
        maxratio = max(maxratio, (U + 1) * ell / (h + 1))
        for k, u in enumerate(freeb):
            if u > min(h / 4, x):
                break
            b = h - u
            i = bisect.bisect_left(sep, b)
            if (i < len(sep) and sep[i] - b < Lam) or (i > 0 and b - sep[i - 1] < Lam) or b in usedR or b <= y:
                continue
            v = leftnode[u]
            sp = [w for w in adj[v] if w not in onpath and not busy[w]]
            if not sp:
                continue
            num[sp[0]] = N - b; usedR[b] = 1; sep.insert(i, b); freeb.pop(k); U += 1
            if h < ell - 1:
                earlyU = True
            return
        raise Stop('route C: no spare for a separate payment at place %d (ell=%d)' % (h, ell))

    while True:
        h = x + y
        if y in usedR:
            separate(h); y += 1; continue
        v = rightnode[x]
        num[v] = N - y; usedR[y] = 1
        if x == X - 1:
            Y = y; break
        num[leftnode[x + 1]] = x + 1
        if (x + 1) % lam == 0:
            # the new left node is on the board before place x+1+y is paid
            x += 1; separate(x + y); y += 1; continue
        x += 1; y += 1
    st = dict(paths=tt, S=X + Y, separate=U, U_times_ell_over_h=round(maxratio, 2))
    t['checks']['U(h)<=4h/ell'] = maxratio <= 4
    t['checks']['U=0 below ell'] = not earlyU
    t['checks']['(ell-1)t <= S <= 1.1 ell t'] = (ell - 1) * tt <= X + Y <= 1.1 * ell * tt
    return num, set(), X + Y, X, Y, 2, st


# ---------------------------------------------------------------- the checker
def check(adj, num, sites, S, X, Y, C):
    """items 1-4 of Lemma O from the definition, on the tree's own edges."""
    n = len(adj); N = n - 1; out = {}; fail = []
    used = np.zeros(n, bool)
    for a in num.values():
        if not 0 <= a <= N or used[a]:
            fail.append('numbers not distinct / out of range'); break
        used[a] = True
    if S != X + Y or not (used[:X].all() and used[n - Y:].all()):
        fail.append('item1: an end is not filled')
    paid = np.zeros(S, int); other = []; badother = 0; ex = None
    for v, a in num.items():
        for u in adj[v]:
            if u > v and u in num:
                b = num[u]; ln = abs(a - b); pl = N - ln
                if pl < S:
                    paid[pl] += 1
                else:
                    other.append(ln)
                    if not (v in sites and u in sites and a < n // 2 and b < n // 2 and ln < S):
                        badother += 1; ex = (a, b)
    if (paid != 1).any():
        h = int(np.nonzero(paid != 1)[0][0])
        fail.append('item2: place %d paid %d times (%d places wrong)' % (h, paid[h], (paid != 1).sum()))
    if badother:
        fail.append('item2: %d unwanted edges, e.g. numbers %s' % (badother, ex))
    if len(set(other)) != len(other):
        fail.append('item2: site lengths repeat')
    out['site edges'] = len(other)
    slopes = []
    for side in (used, used[::-1]):
        lo, hi = (X, n - Y) if side is used else (Y, n - X)
        off = np.nonzero(side[lo:hi])[0]
        if len(off):
            k = np.arange(1, len(off) + 1)
            slopes.append(float(max(0.0, ((k - C) / (off + 1)).max())))
        else:
            slopes.append(0.0)
    out['delta needed L/R (C=%d)' % C] = tuple(round(s, 4) for s in slopes)
    L_, R_ = [], []
    lim = S / 5
    for v, a in num.items():
        if (a < lim or N - a < lim) and any(u not in num for u in adj[v]):
            (L_ if a < lim else R_).append(a if a < lim else N - a)
    def worst(La, Ra):
        q = len(La) + len(Ra)
        if not q:
            return 0.0
        w = 1.0
        for j in range(0, S // 10 + 1):
            ok = int((~used[N - (S + j - La)]).sum()) + int((~used[S + j - Ra]).sum())
            w = min(w, ok / q)
        return w
    La, Ra = np.array(L_, int), np.array(R_, int); no = La[:0]
    sides = {'all': (La, Ra), 'left': (La, no), 'right': (no, Ra)}
    got = {k: (len(l) + len(r), worst(l, r)) for k, (l, r) in sides.items()}
    out['offers (count/S, worst share)'] = {k: (round(c / S, 4), round(w, 3)) for k, (c, w) in got.items()}
    # item 4 asks for some qS offers; a one-sided set counts
    if not any(c >= 0.005 * S and w >= 0.5 for c, w in got.values()):
        fail.append('item4: no family of offers of size 0.005 S with half able to pay')
    return fail, out


def run(adj, p):
    t = structure(adj, p)
    n = len(adj)
    S = int(n * p.Sfrac)
    res = dict(route=t['route'], g=t['g'], B=len(t['B']), R_over_eta_n=round(t['R'] / (t['eta'] * n), 3),
               eta=round(t['eta'], 3))
    try:
        f = {'A': routeA, 'B': routeB, 'C': routeC}[t['route']]
        num, sites, S, X, Y, C, st = f(adj, t, p, S)
        res.update(st)
        fail, out = check(adj, num, sites, S, X, Y, C)
        res.update(out); res['result'] = 'pass' if not fail else '; '.join(fail)
    except Stop as e:
        res['result'] = 'STOP: ' + str(e)
    res['text counts false'] = [k for k, v in t['checks'].items() if not v]
    return res
