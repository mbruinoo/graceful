# Whole trees, tested from the definition.  Rough labelling from ref16.py; words, cuts, end places and the final test
# are the page-fifteen referee's (../long_arms_15_A/whole.py: realise); pieces labelled by page eight reader B's
# labeller (notes/proofs/check_long_arms_8_B/oracle.cpp, only proposes).   ORACLE=path python3 real.py case [control]
import importlib.util, os, random, sys
from ref16 import *
spec = importlib.util.spec_from_file_location('w15', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../long_arms_15_A/whole.py'))
w15 = importlib.util.module_from_spec(spec); spec.loader.exec_module(w15)

WJ = 25; M0 = 15
def sizes(N, out):
    out[N.sid] = int(N.size if N.leaf else N.w)
    if not N.leaf: sizes(N.A, out); sizes(N.B, out)
    return out

def only(N, m, row):
    """whole-number places inside the intervals of the named row, those of no other row first"""
    I = dict(rows(N, m, 0)); others = norm([p for k, J_ in I.items() if k != row for p in J_])
    for alone in (True, False):
        for a, b in I[row]:
            for k in range(1, 8):
                z = Q(int(a + (b - a)*Q(k, 8)))
                if has(I[row], z) and not (alone and has(others, z)): yield z

def case(which):
    if which == 'join':              # upside-down row, then a page-eight join above it: T = (N, G)
        w = 200; xy = lambda: J(Leaf(64_000), Leaf(48_000), 3_200)
        N = J(Leaf(5_000), J(xy(), J(Leaf(60_000), Leaf(45_000), 3_200), 400), w := 50, marked=True)
        m = M0 + WJ
        G = Leaf(30_000); T = J(N, G, WJ)
        for t in only(N, m, 'upside'):
            Zn = strip(build_row(N, t, m, 'upside'))
            x = G.size - t                           # G above N's line or below: F below needs x = |G| - t
            F = end_stretch(G.sid, G.size, G.size, 0, 0)
            for above in (False, True):
                Z = join(strip(build_row(N, t, m, 'upside')), F, WJ, above, wsid=T.sid)
                zz = t + WJ if above else G.size + t + WJ
                try: check(Z, M0, M0, zz); return T, Z, 'upside then join (G %s), N root %s' % ('above' if above else 'below', t)
                except Fail: pass
        raise Fail('none')
    if which == 'deep':              # upside-down row over two stacks: (S, ((S1,(X,Y)), (S2,(X,Y))))
        q = lambda s, x, y: J(Leaf(s), J(Leaf(x), Leaf(y), 3_200), 400, marked=True)
        N = J(Leaf(1_000), J(q(12_000, 90_000, 70_000), q(16_000, 84_000, 64_000), 100), 25, marked=True)
        for z in only(N, M0, 'upside'):
            try:
                Z = strip(build_row(N, z, M0, 'upside')); check(Z, M0, M0, z); return N, Z, 'upside over two stacks, root %s' % z
            except Fail as e: print('  ', e)
        raise Fail('none')

def build_row(N, z, m, row):
    S, B = N.A, N.B; w = N.w
    assert row == 'upside'
    y = z - S.size - w
    Bz = strip(build(B, B.size - y, m + w, S.size + w, vin(N), low=True))
    return upside(Bz, end_stretch(S.sid, S.size, S.size, 0, 0), w, N.sid)

if __name__ == '__main__':
    control = sys.argv[2] if len(sys.argv) > 2 else None
    T, Z, what = case(sys.argv[1])
    n, ok, why, mins = w15.realise(Z, sizes(T, {}), random.Random(5), control)
    print(f"{what}; control={control}: {len(Z.order)} blocks, tree {n} nodes: " +
          (f'exact alpha-labelling; smallest free place/depth {mins}' if ok else 'WRONG: ' + why))
