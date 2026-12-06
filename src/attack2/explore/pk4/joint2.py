import sys
from fractions import Fraction as F
import joint
def run(w, us, fr, secs):
    cs = [F(a, fr) for a in range(0, 3*fr+1)]
    wins = []
    for c in cs:
        if c == 0: wins.append((c, 1, w))
        elif c == 3: wins.append((c, -w, 0))
        else: wins.append((c, -w, w))
    # Fraction*int -> int
    wins2 = [(c, lo, hi) for c, lo, hi in wins]
    class W(list): pass
    st, sol = joint.build(us, [(c, lo, hi) for c, lo, hi in wins2], secs=secs)
    return st, sol, wins2
if __name__ == "__main__":
    w = int(sys.argv[1]); us = list(map(int, sys.argv[2].split(','))); fr = int(sys.argv[3]); secs = float(sys.argv[4])
    st, sol, wins = run(w, us, fr, secs)
    print(st)
    if sol:
        print(sol['d'])
        for (h, l) in sol['pairs']: print('  hub %su%+d -> leaf %su%+d' % (wins[h[0]][0], h[1], wins[l[0]][0], l[1]))
