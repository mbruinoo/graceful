# Repair attempt for even k: band placements of F(1,s,k), c = 0, whose band is s copies of one word W
# (each arm once per copy), with the centre leaf somewhere in the top block.  Find (p, centre slot, W)
# that work (graceful + buildable, c at 0) for every s in 1..S.  Usage: python3 evenword.py k S
import sys, itertools
from core import is_graceful, peel_greedy

def build(k, s, p, cpos, W):
    q = k + 1 - p; m = p + q + s * k
    lab = {'c': 0}; E = []
    tops = []
    for b in range(1, p + 1): lab[('B', b)] = b; E.append(('c', ('B', b)))
    t = 0
    for slot in range(1, q + 1):
        x = m - q + slot
        if slot == cpos: lab['x'] = x; E.append(('c', 'x'))
        else: t += 1; lab[('T', t)] = x; E.append(('c', ('T', t)))
    for j in range(s):
        for i, a in enumerate(W, 1):
            v = ('l', j, i); lab[v] = p + j * k + i; E.append((a, v))
    return lab, E

def graceful_fast(lab, E):
    m = len(E); L = set(abs(lab[a] - lab[b]) for a, b in E); return len(L) == m and max(L) == m

if __name__ == '__main__':
    k = int(sys.argv[1]); S = int(sys.argv[2])
    found = 0
    for p in range(0, k + 1):
        q = k + 1 - p
        arms = [('B', b) for b in range(1, p + 1)] + [('T', t) for t in range(1, q)]
        for cpos in range(1, q + 1):
            for W in itertools.permutations(arms):
                ok = True
                for s in range(1, S + 1):
                    lab, E = build(k, s, p, cpos, W)
                    if not graceful_fast(lab, E) or not peel_greedy(lab, E)[0]: ok = False; break
                if ok:
                    found += 1
                    print('k=%d p=%d centre slot %d/%d W=%s' % (k, p, cpos, q, ' '.join('%s%d' % a for a in W)), flush=True)
    print('k=%d: %d (p, slot, W) work for all s <= %d' % (k, found, S))
