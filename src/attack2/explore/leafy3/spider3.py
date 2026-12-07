# Corollary 3S: a leafy tree whose skeleton is a spider with three legs, two of them of length 1
# (arms with s1, s2 leaves) and the third a path u3 - v2 - ... - vL with leaf counts s3, a2, ..., aL,
# is buildable with at most two runs: Theorem 3A's build with u3 as the seed arm, then the rest of
# the long leg grafted at u3 by end insertions (Theorem G; Lemma E moves them into the seed).
import sys, itertools
from lib3 import norm, insert, canon, run_word
from threearm import s2r, s2r_prime
sys.path.insert(0, '../leafy2')
from dia4conv import run as thmD

def spider_tree(beta, s1, s2, leg):
    E = []; nxt = 1
    for _ in range(beta): E.append((0, nxt)); nxt += 1
    for s in (s1, s2):
        u = nxt; E.append((0, u)); nxt += 1
        for _ in range(s): E.append((u, nxt)); nxt += 1
    prev = 0
    for a in leg:
        v = nxt; E.append((prev, v)); nxt += 1
        for _ in range(a): E.append((v, nxt)); nxt += 1
        prev = v
    return E

def flip(E):
    m = len(E); return norm([(m - b, m - a) for a, b in E])

def build(beta, s1, s2, leg):
    s3, rest = leg[0], list(leg[1:])
    if s1 % 2 == 1 and s2 % 2 == 1 and max(s1, s2) == 1:
        ok, r, E = thmD(beta, [1, 1])                  # c at label 0; graft the whole leg at c
        spine = [0] + list(leg)                        # c gets 0 extra leaves, then u3, v2, ...
        z_top = False; chain = list(leg)
        return graft_chain(E, chain), 1
    if s1 % 2 == 0: E, runs = s2r_prime(beta, s1, s2, s3)
    elif s2 % 2 == 0: E, runs = s2r_prime(beta, s2, s1, s3)
    elif s2 >= 3: E, runs = s2r(beta, s1, s2, s3)
    else: E, runs = s2r(beta, s2, s1, s3)
    for g, r, w in runs: E, _ = run_word(E, g, r, w)
    return graft_chain(flip(E), rest), len(runs)

def graft_chain(E, chain):
    """z at label 0; hang the path v1 - v2 - ... below z, v_i with chain[i-1] leaves, by end insertions:
    v1 on top (joined to the 0-vertex), its leaves at the bottom (joined to the top), v2 at the bottom,
    its leaves on top (joined to the 0-vertex), v3 on top, and so on (Theorem G, alternating ends)."""
    top = lambda E: insert(E, len(E) + 1, 0)            # new top label joined to label 0
    bot = lambda E: insert(E, 0, len(E))                # new label 0 joined to the old top
    side = 'T'
    for a in chain:
        if side == 'T':
            E = top(E)
            for _ in range(a): E = bot(E)
            side = 'B'
        else:
            E = bot(E)
            for _ in range(a): E = top(E)
            side = 'T'
    return E

if __name__ == '__main__':
    cnt = bad = 0
    for beta in range(1, 5):
        for s1 in range(1, 7):
            for s2 in range(1, 7):
                for L in range(1, 5):
                    for leg in itertools.product(range(1, 5), repeat=L):
                        E, k = build(beta, s1, s2, leg)
                        good = canon(list(E)) == canon(spider_tree(beta, s1, s2, leg)) and k <= 2
                        cnt += 1; bad += not good
                        if not good: print('BAD', beta, s1, s2, leg)
    print(f'Corollary 3S: {cnt} spiders (beta <= 4, short arms <= 6, long leg of 1..4 skeleton vertices with 1..4 leaves each), {bad} wrong')
