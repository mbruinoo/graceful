"""Independent small search: does a one- or two-cut piece have a k-gracious put-back labelling?"""
import sys, itertools
from common import parse_forest
from check_a import preorder
def search(k, cuts, cutnum):
    nodes = preorder([(c, parse_forest(t)) for c, t in cuts])
    p = len(nodes) // k
    lab = []; nc = [0]*k; ec = [0]*k
    def go(i):
        if i == len(nodes): return True
        (kind, j), col = nodes[i]
        y = cutnum[j] if kind == 'cut' else lab[j]
        for x in range(k):
            e = (x - y) % k if col == 1 else (y - x) % k
            if nc[x] < p and ec[e] < p:
                nc[x] += 1; ec[e] += 1; lab.append(x)
                if go(i+1): return True
                lab.pop(); nc[x] -= 1; ec[e] -= 1
        return False
    return lab if go(0) else None
if __name__ == '__main__':
    print('5 legs of 2 at one node:', search(5, [(0, '(())'*5)], [0]))
    for name, cuts in [('2 legs + 1 leaf', [(0,'(())(())'),(1,'()')]),
                       ('4 legs + 2 leaves', [(0,'(())'*4),(1,'()'),(1,'()')])]:
        miss = [t for t in itertools.product(range(5), repeat=len(cuts)-1) if search(5, cuts, (0,)+t) is None]
        print(name, 'keys with no labelling:', miss)
