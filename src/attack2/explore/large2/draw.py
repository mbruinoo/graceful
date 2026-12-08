# Step-by-step ASCII drawing of one wfind build.
#   python3 draw.py FILE TAG [EVERY]
# Each line is the rail (labels 0..m left to right).  Inner vertices of the target tree are capital letters
# (lower case while still short of children), leaves are '.', the current conveyor gap is '|'.
# Left column: step number, move (B/T end insertion, a/b feed of left/right receiver), run number,
# the fed vertex.
import sys, string
from describe import parse, nbr

def main():
    fn, tag = sys.argv[1], sys.argv[2]; every = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    line = [l for l in open(fn) if l.split()[0] == tag][0]
    tree, P, mp, mv = parse(line); nb = nbr(tree); ndeg = {v: len(nb[v]) for v in nb}
    inner = sorted(v for v in nb if ndeg[v] > 1)
    # name inner vertices in order of first appearance in the build
    order = list(mp) + [w for _, _, w in mv]
    names = {}; pool = list(string.ascii_uppercase) + list('0123456789') + list('@#$%&')
    for v in order:
        if ndeg[v] > 1 and v not in names: names[v] = pool[len(names)]
    print(f'{tag}: inner vertices (letters in order of appearance):')
    for v in order:
        if v in names: print(f'  {names[v]}: {sum(1 for w in nb[v] if ndeg[w] == 1)} leaves, inner nbrs ' + ''.join(names[w] for w in nb[v] if w in names))
    m = len(P); deg = {}
    for a, b in P: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
    cg, cr, run = -1, 0, 0
    def show(step, mvname, fed):
        s = ''
        for x in range(m + 1):
            if x == cg: s += '|'
            v = mp[x]
            if ndeg[v] == 1: s += '.'
            else: s += names[v] if deg.get(x, 0) == ndeg[v] else names[v].lower()
        print(f'{step:3d} {mvname} r{run:<2d} {fed:2s} {s}')
    show(0, ' ', '  ')
    for i, (g, t, w) in enumerate(mv):
        sh = lambda x: x + 1 if x >= g else x
        r = abs(g - sh(t)); fed = names.get(mp[t], '.')
        if g == 0: kind = 'B'
        elif g == m + 1: kind = 'T'
        else:
            kind = 'a' if t < g else 'b'
            if not (cg == g and cr == r): run += 1
        if kind == 'B' and cg >= 0: cg += 1
        P = [(sh(a), sh(b)) for a, b in P] + [tuple(sorted((g, sh(t))))]
        mp = mp[:g] + [w] + mp[g:]; m += 1
        if kind in 'ab': cg, cr = (g if t < g else g + 1), r
        deg = {}
        for a, b in P: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
        if (i + 1) % every == 0 or i == len(mv) - 1: show(i + 1, kind, fed)

main()
