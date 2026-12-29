# Three single stretches of one letter 1: the spider with three legs of 2 nodes. Every labelling 0..6, from the definition.
from itertools import permutations
E = [(0,1),(1,2),(0,3),(3,4),(0,5),(5,6)]
col = [0,1,0,1,0,1,0]
def count(E, col):
    g = a = 0
    for p in permutations(range(len(col))):
        if len({abs(p[x]-p[y]) for x,y in E}) == len(E):
            g += 1
            L = [p[i] for i in range(len(col)) if col[i] == 0]; H = [p[i] for i in range(len(col)) if col[i] == 1]
            if max(L) < min(H) or max(H) < min(L): a += 1
    return g, a
print('spider 2,2,2: graceful %d, alpha %d' % count(E, col))
print('control, path of 7 nodes: graceful %d, alpha %d' % count([(i,i+1) for i in range(6)], [i%2 for i in range(7)]))
