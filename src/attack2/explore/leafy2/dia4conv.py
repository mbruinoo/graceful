# Leapfrog (one conveyor) construction for trees of diameter <= 4, every step checked against Lemma IC.
# Tree: centre c with b leaves and arms with leaf counts s_1..s_k (in the given order).
# Seed: star with centre c at 0 and K = b + k leaves at labels 1..K. Conveyor gap g = r.
# Arms alternate: s_1 -> right list, s_2 -> left list, s_3 -> right list, ...
# Left list (A side): labels 0 (= c), 1, ..., r-1; right list (B side): labels 2r-1, 2r-2, ..., r.
# Feeding word: b^{s_1} a^{s_2} b^{s_3} a^{s_4} ...   ('a' feeds the left receiver, 'b' the right one).
# Fed positions: right arm j at index (sum of left-arm sizes before it), left arm j at index (sum of
# right-arm sizes before it); every fed index must be <= r-1 and 2r-1 <= K.
import sys, random
from lib import *

def plan(b, s):
    k = len(s); R = s[0::2]; L = s[1::2]
    ridx = [sum(L[:j]) for j in range(len(R))]
    lidx = [sum(R[:j + 1]) for j in range(len(L))]
    need = max(ridx + lidx + [0]) + 1          # r >= need
    K = b + k
    for r in range(need, K + 1):
        if 2 * r - 1 <= K: return r, ridx, lidx
    return None

def run(b, s, verbose=False):
    k = len(s); K = b + k; p = plan(b, s)
    if p is None: return None
    r, ridx, lidx = p
    E = norm([(0, i) for i in range(1, K + 1)])
    g = r                                            # gap between labels r-1 and r
    word = ''.join(('b' if i % 2 == 0 else 'a') * si for i, si in enumerate(s))
    for ch in word:
        m = len(E)
        cat = {(gg, t) for gg, t, rr in catalogue(E) if gg == g and rr == r}
        t = g - r if ch == 'a' else g + r - 1
        assert (g, t) in cat, ('IC fails', b, s, E, g, t)
        E = insert(E, g, t)
        g = g if ch == 'a' else g + 1
    # check tree shape: centre 0, b leaves, arms with the multiset s
    nb = adj(E)
    leaves0 = sum(1 for w in nb[0] if len(nb[w]) == 1)
    arms = sorted(len(nb[w]) - 1 for w in nb[0] if len(nb[w]) > 1)
    ok = leaves0 == b and arms == sorted(s) and all(len(nb[x]) == 1 for w in nb[0] for x in nb[w] if x != 0)
    if verbose: print(draw(E))
    return ok, r, E

if __name__ == '__main__':
    random.seed(1); tried = done = 0
    for trial in range(3000):
        k = random.randint(1, 8); s = [random.randint(1, 5) for _ in range(k)]; b = random.randint(0, 12)
        if 1 + b + k + sum(s) > 60: continue
        res = run(b, s); tried += 1
        if res is None: continue
        assert res[0], (b, s); done += 1
    print(f'random parameter sets {tried}, construction applicable {done}, all checked steps valid and shapes right')
    # the k = 7 corona of a star
    print(run(1, [1] * 7)[2])
