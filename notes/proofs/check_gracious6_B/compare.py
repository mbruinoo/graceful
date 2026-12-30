"""avoid.cpp against plain search: 'does this rooted tree have a listed piece cut away from the root?' must get the same answer.
Full list and random sub-lists; every rooted tree to 9 nodes and random trees, many of them grown so that they nearly avoid the list.
usage: compare.py K CERT AVOID SEED SECONDS [control]
With 'control' the closure program is given each list with one of its lines missing, and a difference must turn up."""
import sys, os, random, subprocess, tempfile, time, json
from cert import read
from trees import *
k, cert, avoid, seed, secs = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5])
rng, lines, t0 = random.Random(seed), read(cert), time.time()
ctl = sys.argv[-1] == 'control'
tmp = tempfile.mkdtemp()


def partree(adj):
    par, order = [-1], {0: 0}
    q = [(0, None)]
    for v, p in q:
        for w in adj[v]:
            if w != p:
                order[w] = len(par)
                par.append(order[v])
                q.append((w, v))
    return par


def graft(pool):
    """a random tree: branches of the pool on a random short stem"""
    s = rng.randint(1, 5)
    ch = None
    for _ in range(s):
        ch = tuple(sorted([rng.choice(pool) for _ in range(rng.choice((0, 1, 1, 2, 2, 3)))] + ([ch] if ch is not None else [])))
    return ch


tot = haves = lists = 0
while time.time() - t0 < secs:
    sub = lines if lists == 0 else rng.sample(lines, rng.choice((5, 20, 60, 200, 800, len(lines) - 5)) if len(lines) > 900 else rng.randint(1, len(lines)))
    p = tmp + '/c'
    open(p, 'w').write('\n'.join(map(json.dumps, sub)))
    subprocess.run([sys.executable, 'prep.py', str(k), p, p + '.t'], check=True, env={**os.environ, 'DROP': str(rng.randint(1, len(sub))) if ctl else ''})
    F = Finder(sub)
    T = [adj_of(t) for n in range(1, 10 if lists == 0 else 7) for t in rooted(n)]
    pool = [t for n in range(1, 8) for t in rooted(n)]
    clean = [t for t in pool if F.find(adj_of(((t),)), down=True) is None] or [()]
    for i in range(400 if lists else 1500):
        P = clean if rng.random() < .8 else pool
        t = graft(P)
        a = adj_of(t)
        if len(a) > 60:
            continue
        T.append(a)
        if rng.random() < .3 and F.find(a, down=True) is None:
            clean.append(t)
    mine = [int(F.find(a, down=True) is not None) for a in T]
    inp = '\n'.join(f'{len(a)} ' + ' '.join(map(str, partree(a)[1:])) for a in T)
    got = list(map(int, subprocess.run([avoid, p + '.t', 'test'], input=inp, capture_output=True, text=True).stdout.split()))
    assert len(got) == len(mine)
    for a, x, y in zip(T, mine, got):
        if x != y:
            if ctl:
                print(f'control: a missing line was noticed at list {lists + 1}')
                sys.exit(0)
            print('DIFFER', partree(a), 'search', x, 'closure', y, 'list size', len(sub))
            sys.exit(1)
    tot += len(T)
    haves += sum(mine)
    lists += 1
if ctl:
    sys.exit('CONTROL FAILED: nothing noticed')
print(f'k={k} seed {seed}: {lists} lists, {tot} rooted trees, {haves} with a piece, {tot-haves} without: same answer every time')
