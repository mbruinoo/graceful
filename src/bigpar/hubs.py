# hubs.py KIND J a1 a2 ..: v (dot 0) with J spares and hubs with a1, a2, .. leaves; KIND v: hubs on v; c: hubs on a neighbour c of v; "cs": c also has one leaf
import sys
def hubs(kind, J, a):
    E = [(0, i + 1) for i in range(J)]; n = J + 1; c = 0
    if kind[0] == 'c': E.append((0, n)); c = n; n += 1
    if kind == 'cs': E.append((c, n)); n += 1
    for k in a:
        E.append((c, n)); h = n; n += 1
        for _ in range(k): E.append((h, n)); n += 1
    return '0 -1 ' + ' '.join('%d-%d' % e for e in E)
if __name__ == '__main__': print(hubs(sys.argv[1], int(sys.argv[2]), list(map(int, sys.argv[3:]))))
