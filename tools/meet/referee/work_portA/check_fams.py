import sys, random
from core import *
from fams import *
random.seed(1)
def tree_ok(line, a, b, L):
    E = tree_TabL(a, b, L); assert sorted(line) == sorted({v for e in E for v in e}); return E
def run(name, L, a0, b0, line, steps, nword):
    E = tree_ok(line, a0, b0, L); adj = adj_of(E)
    replay_order(line, steps, adj)
    PA, PB = ports(line, adj, 'A'), ports(line, adj, 'B')
    pairs = [(ga, gb) for ga in PA for gb in PB if two_port_position(line, adj, ga, gb)]
    assert pairs, (name, L, 'no two-port pair', PA, PB)
    words = ['x' * 8, 'y' * 8, 'xy' * 4, 'yx' * 4] + [''.join(random.choice('xy') for _ in range(nword)) for _ in range(3)]
    for ga, gb in pairs[:1]:
        for wd in words:
            assert grow_tracked(line, E, wd, ga, gb, a0, b0) is not None, (name, L, ga, gb, wd)
    two_steps = sum(1 for s in steps if len(s) == 2)
    return PA, PB, pairs, two_steps
Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
cnt = {}
for L in range(1, Lmax + 1):
    todo = []
    if L >= 10 and L % 12 in (1, 10): todo.append(('F', 0, 0) + F_chain(L))
    if L >= 16 and L % 12 == 4: todo.append(('G', 1, 0) + G_chain(L))
    if L % 30 == 25: todo.append(('W', 1, 0) + W_chain(L))
    if L >= 16 and L % 15 == 1: todo.append(('Z', 1, 0) + Z_chain(L))
    for name, a0, b0, line, steps in todo:
        PA, PB, pairs, ts = run(name, L, a0, b0, line, steps, 30 if L < 120 else 12)
        cnt[name] = cnt.get(name, 0) + 1
        if L < 60 or L % 50 < 3: print(name, L, 'dots', len(line), 'steps', len(steps), 'two-leaf', ts, 'A-ports', PA, 'B-ports', PB, 'pair', pairs[0])
print('checked', cnt)
# F chain graceful for every L = 1, 2 mod 4 (writeup: from 5)
ok = []
for L in range(5, Lmax + 1):
    if L % 4 in (1, 2):
        line, steps = F_chain(L); E = tree_ok(line, 0, 0, L); replay_order(line, steps, adj_of(E)); ok.append(L)
        line_ports = (ports(line, adj_of(E), 'A'), ports(line, adj_of(E), 'B'))
        two = any(two_port_position(line, adj_of(E), ga, gb) for ga in line_ports[0] for gb in line_ports[1])
        assert two == (L % 12 in (1, 10)), (L, line_ports)
print('F chain graceful and two ports exactly at L = 1, 10 mod 12, for every L = 1, 2 mod 4 in [5, %d]: %d values' % (Lmax, len(ok)))
