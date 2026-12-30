# random trees (three shapes), same parent-list format as trees.py. usage: randtrees.py n how_many
import random, sys
n, T = int(sys.argv[1]), int(sys.argv[2])
random.seed(n)
for t in range(T):
    par = []
    for i in range(1, n):
        m = t % 3
        p = (random.randrange(i) if m == 0 else
             (random.randrange(min(i, 4)) if random.random() < .6 else i - 1) if m == 1 else
             (i - 1 if random.random() < .7 else random.randrange(i)))
        par.append(p)
    print(' '.join(map(str, par)))
