# Proposed repair for even k = 2p (referee BR): c = 0, B_1..B_p at 1..p, centre leaf at m-p,
# T_1..T_p at m-p+1..m (T_tau at m-p+tau), band p+1..p+sk = s copies of  T_p ... T_1 B_p ... B_1;
# beta-1 further centre leaves by top insertions (new top label joined to the vertex at 0 = c).
# Checks graceful, F(beta,s,k), buildable, c at 0, and the band criterion data (i),(ii),chain.
import sys
from core import ranks, is_graceful, peel_greedy, is_F
from bandbreak import analyse

def even_recipe(beta, s, k):
    assert k % 2 == 0; p = k // 2; m = (s + 1) * k + 1
    lab = {'c': 0}; E = []
    for b in range(1, p + 1): lab[('B', b)] = b; E.append(('c', ('B', b)))
    lab['x'] = m - p; E.append(('c', 'x'))
    for tau in range(1, p + 1): lab[('T', tau)] = m - p + tau; E.append(('c', ('T', tau)))
    for j in range(s):
        for t in range(1, k + 1):
            v = ('l', j, t); lab[v] = p + j * k + t
            E.append(((('T', p + 1 - t) if t <= p else ('B', k + 1 - t)), v))
    for i in range(beta - 1):
        M = max(lab.values()) + 1; lab[('X', i)] = M; E.append(('c', ('X', i)))
    return lab, E

if __name__ == '__main__':
    bad = tot = 0
    for beta in range(1, 6):
        for s in range(1, 8):
            for k in range(2, 41, 2):
                lab, E = even_recipe(beta, s, k); tot += 1
                pos = ranks(lab, set(lab))
                ok = is_graceful(pos, E) and is_F(lab, E, beta, s, k, 'c') and lab['c'] == 0 and peel_greedy(lab, E)[0]
                if beta == 1 and k <= 16:   # band analysis with the proof's criterion (asserts inside)
                    m = len(E); relab = {('v', lab[v]): lab[v] for v in lab}
                    E2 = [(('v', lab[a]), ('v', lab[b])) for a, b in E]
                    res = analyse(relab, E2, k // 2, k // 2 + 1)
                    ok = ok and res['i'] and res['ii'] and res['chain']
                if not ok: bad += 1; print('BAD', beta, s, k)
    print('even recipe, beta<=5, s<=7, even k<=40:', tot, 'cases, bad', bad)
    for beta, s, k in [(1, 2, 200), (3, 5, 100), (1, 9, 100), (2, 1, 500)]:
        lab, E = even_recipe(beta, s, k); pos = ranks(lab, set(lab))
        print('large', beta, s, k, is_graceful(pos, E), is_F(lab, E, beta, s, k, 'c'), lab['c'], peel_greedy(lab, E)[0])
