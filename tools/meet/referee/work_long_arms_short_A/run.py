import sys, random, itertools, collections
from ref import *
C = collections.Counter()
def rword(rng, n, alpha='0123'):
    w = ''
    while nn(w) < n:
        c = rng.choice(alpha)
        if c == '0' and w.endswith('00'): c = '1'
        w += c
    return w
def small_good(rng, lo=26, hi=29, pre=''):
    """good stretch of the smallest sizes: often a comb with a single other letter anywhere in the window"""
    while True:
        k = rng.randrange(5)
        if k == 0: w = rword(rng, lo)
        elif k == 1:
            w = rword(rng, lo, '13'); i = rng.randrange(len(w)); w = w[:i]+rng.choice('02')+w[i+1:]
        elif k == 2: w = '00'+rng.choice('123')+rword(rng, lo-5)
        elif k == 3: w = rword(rng, lo-3)+'00'
        else: w = rword(rng, lo, rng.choice(['03', '01', '23', '0011', '113']))
        if good(w) and nn(w) <= hi: return w
what = sys.argv[1]
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
if what == 'rows':
    for r in ROWS:
        w, c, xd, pl = r[0], int(r[1]), int(r[2]), list(map(int, r[3:]))
        (adj, _, _), x = u_block(w, pl); col = colours(adj)
        assert len(pl) == len(adj) and c == 4 == pl[0] and '000' not in w and 0 <= xd <= 3
        assert col.count(col[x])-1-pl[x] == xd
        lab = [pl[v] if col[v] == 0 else len(adj)-1-pl[v] for v in range(len(adj))]
        check_alpha(adj, lab)
    n = 0
    for t in itertools.product('0123', repeat=8):
        w = ''.join(t)
        if '000' not in w: n += 1; assert any(w[:m] in TABLE for m in range(1, 9))
    print(len(ROWS), 'rows right;', n, 'words covered')
if what == 'one':
    # every one of the 608 starts, with tails of the smallest size; Y at o - r around 3/4
    NT = int(sys.argv[3])
    for P in TABLE:
        done = False; tries = 0; kinds = set()
        while tries < NT:
            tries += 1
            pre = P + rword(rng, nn('1'*(8-len(P))), '0123')[:8-len(P)]
            pre = (pre + '1'*8)[:8]
            if '000' in pre: continue
            tail = small_good(rng); X = pre+tail
            if '000' in X or not X.startswith(P): continue
            G = small_good(rng)
            oX = counts(X)[1]
            want = rng.choice([3, 4, 3, 4, 2, 9])
            for _ in range(400):
                Y = small_good(rng, max(26, 2*(oX-want)+rng.randrange(-6, 7)), 200)
                if oX - counts(Y)[0] == want: break
            k, diff = theorem1(G, X, Y); C[k, min(max(diff, 2), 5)] += 1; C['trees'] += 1
        if len([1 for _ in [0]]) and list(TABLE).index(P) % 50 == 0: print(list(TABLE).index(P), sorted(C.items(), key=str), flush=True)
    print(sorted(C.items(), key=str))

def ok_r(w): return good(w) or good(w[::-1])
if what in ('two', 'three'):
    NT = int(sys.argv[3])
    def leaf(lo, hi, after=0):
        while True:
            w = small_good(rng, lo, hi)
            if after:
                pre = rword(rng, after*2)[:after]; w = pre+w
                if '000' in w or not good(w[after:]): continue
            return w
    pool = []
    done = 0; heights = collections.Counter()
    def ht(T): return 0 if isinstance(T, str) else 1+max(ht(T[1]), ht(T[2]))
    while done < NT:
        if what == 'two':
            R = leaf(26, rng.choice([26, 27, 28, 29, 40])); X = leaf(26, 29, 8); o = counts(X)[1]
            Y = leaf(max(26, 2*(o-4)), 2*(o-4)+40)
            if o > counts(Y)[0]+3: continue
            T = (R, X, Y); qs = range(K(T)+1)
            C['o-r', min(o-counts(Y)[0], 3)] += 1
        else:
            if not pool:                 # pools of arms by height, joined where the page's conditions hold
                pool = [[leaf(26, rng.choice([29, 40, 50, 90, 200, 400, 900]), rng.choice([0, 8, 8])) for _ in range(300)]]
                pool[0] += [leaf(26, 29, 8) for _ in range(100)]
                for h in range(1, 5):
                    if not pool[h-1]: break
                    lower = [z for p in pool for z in p]; new = []; tries = 0
                    Rs = [leaf(26, rng.choice([34, 40, 60, 100, 300]), rng.choice([0, 8])) for _ in range(60)]
                    info = {id(z): (rn(z), K(z), good(top(z)[8:])) for z in lower}
                    while len(new) < 80 and tries < 100000:
                        tries += 1
                        X, Y = rng.choice(pool[h-1]), rng.choice(lower)
                        if rng.random() < .5: X, Y = Y, X
                        (_, ox), _, okx = info[id(X)]; (ry, _), ky, _ = info[id(Y)]
                        t = ox-4; d = ry-1-t
                        if okx and t >= 0 and d >= 0 and (t <= ky or d <= ky): new.append((rng.choice(Rs), X, Y))
                    pool.append(new); print('height', h, len(new), 'arms', flush=True)
            h = rng.choice([k for k in range(1, len(pool)) if pool[k]]); T = rng.choice(pool[h])
            X, Y = T[1], T[2]; t = rn(X)[1]-4
            C['Y', 'leaf' if isinstance(Y, str) else 'joined by place' if t <= K(Y) else 'joined by depth'] += 1
            C['edge t', t == K(Y), 'd', rn(Y)[0]-1-t == K(Y)] += 1
            qs = [0, K(T)]
            heights[ht(T)] += 1
        for q in qs:
            res = label(T, q); done += 1; C['nodes', len(res[0])//500*500] += 1
        print(done, end=' ', flush=True)
    print('\n', what, done, 'trees right', sorted(heights.items()), sorted(C.items(), key=str))
