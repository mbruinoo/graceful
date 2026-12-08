# verify.py FILE... : replay every 'found' line of lfind output; check each step is the stated move
# and gives a graceful tree placement, and that the final placement, read through final=, is the tree.
import sys
def graceful(E, N):
    L = sorted(abs(a - b) for a, b in E)
    return L == list(range(1, N))
def is_tree(E, N):
    p = list(range(N))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in E:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        p[ra] = rb
    return len(E) == N - 1
bad = good = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        if 'status=found' not in line: continue
        F = dict(tok.split('=', 1) for tok in line.split()[1:] if '=' in tok)
        st = F['start'].split(':', 1)[1]
        E = [tuple(map(int, e.split('-'))) for e in st.split(',')]
        N = len(E) + 1; ok = graceful(E, N) and is_tree(E, N)
        for step in (F['steps'].split(',') if F.get('steps') else []):
            k, gs, es = step.split(':')
            gaps = list(map(int, gs.split('/')))
            parts = es.split(';'); rem = None; newE = []
            for p in parts:
                if p.startswith('-'): rem = tuple(map(int, p[1:].split('-')))
                else: newE.append(tuple(map(int, p.split('-'))))
            def sh(z): return z + sum(1 for g in gaps if z >= g)
            pts = [gaps[0]] if len(gaps) == 1 else [gaps[0], gaps[1] + 1]
            old = [e for e in E if rem is None or tuple(sorted(e)) != tuple(sorted(rem))]
            if rem is not None and len(old) != len(E) - 1: ok = False
            E2 = [(sh(a), sh(b)) for a, b in old] + newE
            N2 = N + len(pts)
            # move shape
            deg = {x: 0 for x in pts}
            for a, b in newE:
                for x in (a, b):
                    if x in deg: deg[x] += 1
            if k == 'L': ok &= len(newE) == 1 and deg[pts[0]] == 1
            if k == 'S': ok &= rem is not None and sorted(x for e in newE for x in e if x != pts[0]) == sorted(map(sh, rem)) and all(pts[0] in e for e in newE)
            if k == 'P': ok &= sorted(deg.values()) == [1, 2] and any(set(e) == set(pts) for e in newE)
            if k == 'D': ok &= sorted(deg.values()) == [1, 1] and not any(set(e) == set(pts) for e in newE)
            E, N = E2, N2
            ok &= graceful(E, N) and is_tree(E, N)
        fm = list(map(int, F['final'].split(',')))
        T = set(frozenset(map(int, e.split('-'))) for e in F['tree'].split()) if 'tree' in F else None
        tree = line.split('tree=')[1].split()
        T = set(frozenset(map(int, e.split('-'))) for e in tree)
        ok &= set(frozenset((fm[a], fm[b])) for a, b in E) == T and N == len(T) + 1
        if ok: good += 1
        else: bad += 1; print('BAD', line.split()[0])
print(f'verified {good} witnesses, {bad} bad')
