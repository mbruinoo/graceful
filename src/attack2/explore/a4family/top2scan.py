import sys, time
from model import solve
from top2 import topx
for spec in sys.argv[3:]:
    out = []
    for J in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        a, c = eval(spec, dict(J=J))
        r = solve(J, topx(a, c), secs=8)
        out.append('%d%s' % (J, {'infeasible': '.', 'timeout': '?'}[r] if isinstance(r, str) else '#'))
    print(spec, ' '.join(out), flush=True)
