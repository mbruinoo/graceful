# famF.py J AMAX BMAX: rooted cases F(j; a, b), y a new leaf on hub P; prints "v y edges" (a, b count leaves before y)
import sys
j, X, Y = map(int, sys.argv[1:4])
for a in range(X + 1):
    for b in range(Y + 1):
        E = [(0, 1), (1, 2), (1, 3)]; k = 4
        for h, c in ((0, j), (2, a), (3, b)):
            for _ in range(c): E.append((h, k)); k += 1
        E.append((2, k)); print(0, k, ' '.join('%d-%d' % e for e in E))
