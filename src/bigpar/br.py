# br.py RES TREES: bracket strings (root v outermost) of the trees in RES that were not FOUND; with ALL as RES: of every tree
import sys
def br(v, E):
    A = {}
    for a, b in E: A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    f = lambda x, p: '(' + ''.join(sorted((f(y, x) for y in A[x] if y != p), reverse=True)) + ')'
    return f(v, -1)
if __name__ == '__main__':
    T = [l.split() for l in open(sys.argv[2])]
    ids = range(len(T)) if sys.argv[1] == 'ALL' else sorted(int(l.split()[0]) for l in open(sys.argv[1]) if ' FOUND ' not in l)
    for i in ids: print(br(int(T[i][0]), [tuple(map(int, e.split('-'))) for e in T[i][2:]]))
