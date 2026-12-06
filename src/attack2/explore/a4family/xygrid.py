import sys
from model import solve
J = int(sys.argv[1]); secs = float(sys.argv[2])
res = {}
for x in range(1, J):
    row = ''
    for y in range(J, 2*J-1):
        U = sorted(set(range(J)) - {x} | {y})
        def ex(md, V, J, U=U):
            for i, v in enumerate(V): md.Add(v["u1"] == U[i])
        r = solve(J, ex, secs=secs)
        row += {'infeasible': '.', 'timeout': '?'}.get(r, '#') if isinstance(r, str) else '#'
    print('x=%2d' % x, row, flush=True)
