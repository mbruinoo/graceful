"""trace.py -- print the two stacks along a walk (abstract simulation; the walk itself is replayed
literally by gwalk.replay).  Left stack bottom->top | right stack top->bottom (labels increase to
the right, so this is just the labels in order with the gap marked).  Receivers in [brackets]."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gwalk as GW

def name(v):
    if v[0] == 'h': return 'H%d' % v[1]
    return {'a': 'a', 'l': 'l'}.get(v[0], '?')

def show(lab, need, g, r):
    A, B = g - r, g + r - 1
    out = []
    for x, v in enumerate(lab):
        s = name(v) + ('' if need[x] == 0 else '*')
        if x == A or x == B: s = '[' + s + ']'
        out.append(s)
        if x == g - 1: out.append('|')
    if g == 0: out.insert(0, '|')
    return ' '.join(out)

def trace(lob, blocks, g, moves, seedP=None, seedlab=None, seedneed=None):
    lab = list(seedlab); need = list(seedneed)
    m = len(lab) - 1
    r = None
    P = list(seedP)
    print('   ', show(lab, need, g, GW.gap_r(P, g)))
    for side, step, tag in moves:
        r = GW.gap_r(P, g)
        t = g - r if side == 'L' else g + r - 1
        need[t] -= 1
        if tag.startswith('arm'): v, nd = ('a',), int(tag[3:])
        elif tag.startswith('hub'):
            j = int(tag[3:]); v = ('h', j)
            nd = lob.betas[j] + sum(1 + s for s in lob.arms[j]) + (1 if j + 1 < lob.L else 0)
        else: v, nd = ('l',), 0
        P, lab, _ = GW.insert(P, lab, g, t, v)
        need = need[:g] + [nd] + need[g:]
        g += step
        print('%-9s' % (side + ('+' if step else '0') + ('' if tag == 'leaf' else tag)), show(lab, need, g, GW.gap_r(P, g)))

if __name__ == '__main__':
    import ast
    arms = ast.literal_eval(sys.argv[1])
    lob = GW.LB.Lobster([1] * len(arms), arms)
    P, lab, codes = GW.seed_single(lob)
    for g in (0, 1):
        res = GW.search(codes, g, 1, 10 ** 6)
        if res:
            GW.replay(lob, 'single', g, res)
            trace(lob, 'single', g, res, [], lab, [GW.need(codes[0])])
            break
