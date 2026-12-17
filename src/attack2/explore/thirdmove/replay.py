# replay.py FILE... : independent check of gm build chains, straight from the definitions.
# For every step it rebuilds the next placement from the previous one and the declared move, and compares with the
# printed edge list.  Definitions:
#   insert labels X_1 < ... < X_k (new labelling 0..m+k): old label z -> the z-th label not in {X_i}, in order.
#   L/D/T/4/5: k new edges, each joins a distinct X_i to an OLD vertex.     P: edges a-u (u old), a-b (a, b the two X).
#   E: one X; one old edge u-v (shifted) is removed and replaced by u-X, X-v.
#   H: labels kept; u-w (one or two w) replaced by v-w; v = 2w-u (one) or w1+w2-u (two); v not in the moved branches.
# Then: lengths exactly 1..m', a tree on labels 0..m', and the last placement is isomorphic to the target.  Seed: the edge 0-1, or (reported as seed_m=..) any graceful tree.
import sys, networkx as nx
def edges_of(s): return frozenset(tuple(sorted(map(int, e.split('-')))) for e in s.split())
def check(lines):
    tree = list(map(int, lines[0].split()[1:])); T = nx.Graph([(tree[i], tree[i+1]) for i in range(0, len(tree), 2)])
    prev = None; nsteps = 0; kinds = {}
    for ln in lines[1:]:
        if ln.startswith('['): ln = ln.split('] ', 1)[1]
        head, st = ln.split(' | '); m = int(st.split(':')[0].split('=')[1]); E = edges_of(st.split(':', 1)[1])
        assert sorted(b - a for a, b in E) == list(range(1, m + 1)), "not graceful"
        G = nx.Graph(list(E)); assert nx.is_tree(G) and G.number_of_nodes() == m + 1, "not a tree"
        p = head.split()
        if p[0] == 'seed':
            if E != frozenset({(0, 1)}): kinds['seed_m=%d' % m] = 1   # larger seed: only graceful-tree checked
        else:
            kind = p[0]; kinds[kind] = kinds.get(kind, 0) + 1; pm = max(b for a, b in prev)
            if kind == 'H':
                u = int(p[1][2:]); v = int(p[2][2:]); ws = [int(x[2:]) for x in p[3:]]
                assert v == (2 * ws[0] - u if len(ws) == 1 else ws[0] + ws[1] - u) and v != u
                Gp = nx.Graph(list(prev))
                for w in ws: assert Gp.has_edge(u, w)
                Gp.remove_edges_from([(u, w) for w in ws])
                for w in ws: assert not nx.has_path(Gp, w, v), "v inside moved branch"
                new = set(prev) - {tuple(sorted((u, w))) for w in ws} | {tuple(sorted((v, w))) for w in ws}
                assert frozenset(new) == E and m == pm
            else:
                i = p.index('X'); X = []; j = i + 1
                while j < len(p) and not p[j].startswith('+'): X.append(int(p[j])); j += 1
                add = [tuple(map(int, x[1:].split('-'))) for x in p[j:] if x.startswith('+')]
                rem = [tuple(map(int, x[1:].split('-'))) for x in p[j:] if x.startswith('-')]
                k = len(X); assert m == pm + k
                olds = [z for z in range(m + 1) if z not in X]; sh = {z: olds[z] for z in range(pm + 1)}
                shifted = {tuple(sorted((sh[a], sh[b]))) for a, b in prev}
                Xs = set(X)
                if kind in 'LDT45':
                    assert k == {'L': 1, 'D': 2, 'T': 3, '4': 4, '5': 5}[kind] and len(add) == k and not rem
                    assert sorted(e[1] for e in add) == sorted(X) and all(e[0] not in Xs for e in add)
                elif kind == 'P':
                    assert k == 2 and len(add) == 2 and not rem
                    (u, a), (a2, b) = add; assert a == a2 and u not in Xs and {a, b} == Xs
                elif kind == 'E':
                    assert k == 1 and len(add) == 2 and len(rem) == 1
                    (u, x1), (x2, v) = add; r = tuple(sorted(rem[0])); assert x1 == x2 == X[0] and r == tuple(sorted((u, v))) and r in shifted
                    shifted.discard(r)
                new = shifted | {tuple(sorted(e)) for e in add}
                assert frozenset(new) == E, "declared move does not give the printed placement"
        nsteps += 1; prev = E
    assert nx.is_isomorphic(nx.Graph(list(prev)), T), "final is not the target"
    return nsteps, kinds
for fn in sys.argv[1:]:
    block = None
    for line in open(fn):
        line = line.rstrip('\n')
        if line.startswith('TREE'): block = [line]
        elif line == 'END' and block:
            try: n, kinds = check(block); print(fn, "OK", n, "placements, moves:", kinds)
            except AssertionError as e: print(fn, "FAIL", e)
            block = None
        elif block is not None: block.append(line)
