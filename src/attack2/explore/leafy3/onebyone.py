# "One arm per run": seed = caterpillar (arm u_k with all its leaves, centre c with all its other
# neighbours as leaves, in some order); then each remaining arm gets all its leaves in ONE burst at a gap
# where it is a receiver (a single-letter run a^s or b^s, Lemma C). Depth-first over orders and gaps.
import sys, itertools
from lib3 import norm, catalogue, insert, canon
from genstar import tree

def seeds(beta, s, last):
    """nested seeds: u_last on top with leaves 0..s_last-1, c = s_last, c's other neighbours above c in
    every order (patterns of which slot holds which arm)."""
    others = [i for i in range(len(s)) if i != last]
    q = beta + len(others)
    sl = s[last]
    for slots in itertools.permutations(range(q), len(others)):
        c = sl; m = sl + q + 1
        E = [(l, m) for l in range(sl)] + [(c, c + 1 + x) for x in range(q)] + [(c, m)]
        pos = {others[t]: c + 1 + slots[t] for t in range(len(others))}
        yield norm(E), pos

def feed_all(E, pos, todo, s, path):
    if not todo: return path
    for a in todo:
        u = pos[a]
        for g, t, r in catalogue(E):
            if t != u: continue
            F = E; uu = u; gg = g; newpos = dict(pos)
            for _ in range(s[a]):
                F = insert(F, gg, uu if True else None)
                for k in newpos:
                    if newpos[k] >= gg: newpos[k] += 1
                if uu >= gg: uu += 1
                if t > g - 1 + 0 and t >= g: pass
                gg = gg + 1 if t >= g else gg      # right feed moves the gap
            res = feed_all(F, newpos, [b for b in todo if b != a], s, path + [(a, g, r)])
            if res is not None: return res
    return None

def onebyone(beta, s):
    for last in range(len(s)):
        for E, pos in seeds(beta, s, last):
            res = feed_all(E, pos, [i for i in range(len(s)) if i != last], s, [])
            if res is not None: return last, E, pos, res
    return None

if __name__ == '__main__':
    import random
    for beta in range(1, 4):
        for k in (3, 4, 5):
            for s in itertools.combinations_with_replacement(range(1, 6), k):
                s = tuple(sorted(s, reverse=True))
                if 1 + beta + k + sum(s) > int(sys.argv[1]): continue
                res = onebyone(beta, s)
                print(f'S{beta};{",".join(map(str, s))}', 'ok' if res else 'NONE', res[3] if res else '')
