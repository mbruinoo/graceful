# nameF.py: stdin rooted cases of famF.py -> F(j;a,b)
import sys
for l in sys.stdin:
    p = l.split(); d = {}
    for e in p[2:]:
        for x in e.split('-'): d[int(x)] = d.get(int(x), 0) + 1
    print('F(%d;%d,%d)' % (d[0] - 1, d[2] - 2, d[3] - 1), end=' ')
print()
