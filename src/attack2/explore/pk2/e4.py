import sys; from cps import *
# k=4t+3, one swap: p=(3k+5)/2 up, 2k+1 -> 1 down. lower: [k+1,(3k+3)/2]->2k, [(3k+7)/2,2k-1]->2k+1
for k in map(int, sys.argv[1:]):
    p = (3*k+5)//2
    fix = [(h, 2*k-h) for h in range(k+1, p)] + [(h, 2*k+1-h) for h in range(p+1, 2*k)] + [(2*k+1, 1)]
    def ex(md, x, k):
        for (h, f), b in x.items():
            if h == p and f < k: md.Add(b == 0)
    st, P = run(k, fix, secs=30, extra=ex)
    if P is None: print(k, st); continue
    show(k, P, st)
