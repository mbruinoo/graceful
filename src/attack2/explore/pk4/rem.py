import sys
from lowscan import *
def mirror_rem(k, fixed):
    hubs, need, leaves, Ls = resP.data(k)
    need = dict(need); leaves = set(leaves); Ls = set(Ls)
    for h, f in fixed:
        need[h] -= 1; leaves.remove(f); Ls.remove(abs(h-f))
    I = sorted((3*k+1-h) for h in need for _ in range(need[h]))
    J = sorted(f-3*k-1 if f > 2*k else -(k-f) for f in leaves)   # lower leaves as negative -b
    return I, J, sorted(Ls)
if __name__ == "__main__":
    al, be, e1, e2 = map(int, sys.argv[1:5])
    for k in map(int, sys.argv[5:]):
        for Q, ap in lower_design(k, al, e1, e2, be):
            I, J, S = mirror_rem(k, Q)
            h = k//2
            print('k', k, 'down', Q[-2:], 'ap', ap, 'i_p', 2*k+1-ap)
            print('  I', [i for i in I])
            print('  J', J)
            print('  S odd', [s for s in S if s % 2], ' even', [s for s in S if s % 2 == 0])
            st, P = remainder_solve(k, Q, 20)
            print('  ', st)
