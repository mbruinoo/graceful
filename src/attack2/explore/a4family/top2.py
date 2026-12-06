# top structure: regular stems u1=i, u3=J+i for i != a,c; hook stems (a,c) and (J+a,J+c)
import sys
from model import solve, to_core
from check import hyp
def topx(a, c, more=None):
    def ex(md, V, J):
        idx = [i for i in range(J) if i not in (a, c)]
        for v, i in zip(V, idx): md.Add(v["u1"] == i); md.Add(v["u3"] == J + i)
        md.Add(V[J-2]["u1"] == a); md.Add(V[J-2]["u3"] == c)
        md.Add(V[J-1]["u1"] == J + a); md.Add(V[J-1]["u3"] == J + c)
        if more: more(md, V, J, a, c)
    return ex
if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2])
    for a in range(J):
        row = ''
        for c in range(J):
            if c <= a: row += ' '; continue
            r = solve(J, topx(a, c), secs=secs)
            row += {'infeasible': '.', 'timeout': '?'}[r] if isinstance(r, str) else '#'
        print('a=%2d' % a, row, flush=True)
