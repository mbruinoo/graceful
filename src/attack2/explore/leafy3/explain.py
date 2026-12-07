# Explain cvsearch witnesses in queue language (README §15 conveyor): for each run, the two queues
# (head first) with the role of each vertex in the FINAL tree, the word, and which vertex each letter feeds.
# Roles: c = a skeleton vertex of skeleton degree >= 3 (or the max-degree skeleton vertex), skeleton
# vertices are named by their leaf count, leaves by their neighbour.
import sys
from lib3 import replay, run_word, adj, draw

def roles(E):
    nb = adj(E); n = len(nb)
    core = [v for v in range(n) if len(nb[v]) > 1]
    name = {}
    order = sorted(core, key=lambda v: (-sum(1 for w in nb[v] if len(nb[w]) > 1), -len(nb[v])))
    for i, v in enumerate(order):
        nl = sum(1 for w in nb[v] if len(nb[w]) == 1)
        name[v] = ('c' if i == 0 else 'u' + str(i)) + f'[{nl}]'
    for v in range(n):
        if len(nb[v]) == 1: name[v] = 'l(' + name[nb[v][0]].split('[')[0] + ')'
    return name

def explain(wit, out=print):
    R = replay(wit)
    # final placement
    E = None
    for P, g, r, word in R: E, _ = run_word(P, g, r, word)
    final = E
    # track identity of labels through insertions: ids = final labels
    # replay again keeping, for each current label, its final label
    for idx, (P, g, r, word) in enumerate(R):
        # compute map current label -> final label by replaying the rest
        m = len(P); cur = list(range(m + 1))   # ids for labels of P
        ids = list(range(m + 1)); newid = m + 1
        # replay all runs from this one onwards to map labels of P to final labels
        lab = list(range(m + 1)); tot_E = P; seq = []
        # simulate label shifts
        pos = {i: i for i in range(m + 1)}   # id -> label
        Eb = P; gg = g
        for jdx in range(idx, len(R)):
            P2, g2, r2, w2 = R[jdx]
            gg = g2
            for ch in w2:
                t = gg - r2 if ch == 'a' else gg + r2 - 1
                for k in pos:
                    if pos[k] >= gg: pos[k] += 1
                pos[newid] = gg; newid += 1
                if ch == 'b': gg += 1
        name = roles(final)
        nm = lambda lbl: name[pos[lbl]]
        out(f'run {idx+1}: gap {g}, r = {r}, word {word}')
        Lq = [nm(g - r + i) if g - r + i >= 0 else '-' for i in range(r)]
        Rq = [nm(g + r - 1 - i) if g + r - 1 - i <= m else '-' for i in range(r)]
        out('   left queue (head first):  ' + ' '.join(Lq))
        out('   right queue (head first): ' + ' '.join(Rq))
        # fed vertices
        pos2 = {i: i for i in range(m + 1)}; nid = m + 1; gg = g; fed = []
        inv = lambda lbl: [k for k, v in pos2.items() if v == lbl][0]
        for ch in word:
            t = gg - r if ch == 'a' else gg + r - 1
            tid = inv(t)
            for k in pos2:
                if pos2[k] >= gg: pos2[k] += 1
            pos2[nid] = gg
            fed.append(f'{ch}:{name[pos[tid]] if tid in pos else "?"}')
            # map new id to final id: new vertices created in this run in order -> same order in pos
            nid += 1
            if ch == 'b': gg += 1
        out('   feeds: ' + ' '.join(fed))
    out('final: ' + ' '.join(f'{a}-{b}' for a, b in final))

if __name__ == '__main__':
    for line in open(sys.argv[1]):
        f = line.split()
        if len(sys.argv) > 2 and sys.argv[2] not in line: continue
        if f[1].startswith('runs=') and int(f[1][5:].split('(')[0]) >= 1:
            print('==', f[0], f[1]); explain(line.split(' ', 3)[3].strip()); print()
