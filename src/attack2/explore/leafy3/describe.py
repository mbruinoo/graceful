# Describe leafy trees by skeleton + leaf counts: spider skeleton -> "centre beta; legs (leaf counts from the
# centre outwards)"; caterpillar skeleton -> spine with leaf counts and pendant skeleton leaves.
import sys
from lib3 import nbrs, features
def describe(n, E):
    nb = nbrs(n, E); core = [v for v in range(n) if len(nb[v]) > 1]; cs = set(core)
    lf = {v: sum(1 for w in nb[v] if len(nb[w]) == 1) for v in core}
    sk = {v: [w for w in nb[v] if w in cs] for v in core}
    br = [v for v in core if len(sk[v]) >= 3]
    if len(br) == 1:
        c = br[0]; legs = []
        for w in sk[c]:
            leg = []; p, x = c, w
            while True:
                leg.append(lf[x]); nx_ = [y for y in sk[x] if y != p]
                if not nx_: break
                p, x = x, nx_[0]
            legs.append(tuple(leg))
        return f'spider c={lf[c]} legs=' + ' '.join('-'.join(map(str, l)) for l in sorted(legs, reverse=True))
    return 'branch ' + ' | '.join(f'{lf[v]}:[' + ','.join(str(lf[w]) + ('*' if len(sk[w]) > 1 else '') for w in sk[v]) + ']' for v in br)
if __name__ == '__main__':
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        inp = {l.split()[0]: [tuple(map(int, x.split('-'))) for x in l.split()[1:]] for l in open(f'leafy_{n}.txt')}
        for l in open(f'cv{n}.out'):
            f = l.split(); runs = int(f[1][5:].split('(')[0])
            if runs >= 2:
                F = features(n, inp[f[0]])
                if F['type'] in sys.argv[3].split(','): print(n, runs, F['type'], describe(n, inp[f[0]]))
