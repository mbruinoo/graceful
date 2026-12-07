"""Working one-gap moves at NON-clean cuts: what do C and R look like?  usage: nonclean.py m k"""
import sys, collections
from dump import gracefuls, attempt
m, k = int(sys.argv[1]), int(sys.argv[2]); w = 2*k
shapes = collections.Counter(); ex = {}
for E in gracefuls(m):
    for p in range(1, m+1):
        C = sorted(b-a for a, b in E if a < p <= b); t = m - len(C)
        if C == list(range(t+1, m+1)): continue
        for X in range(m+1):
            r = attempt(E, m, k, X, p)
            if r and r[0] is not None:
                legs, R, S, x = r
                d = p - x if x < p else x - (p+w-1)
                NC = sorted(set(range(1, m+1)) - set(C))
                key = "R-minus-interval=%s" % (sorted(set(R) - set(range(min(R), min(R)+w))) and "no" or "yes")
                # classify: is C an up-set mod w (i.e. R an interval)? 
                shapes[key] += 1
                if len(ex) < 12 and key not in ex or len(ex) < 12 and len(ex) < 12 and (key, len(ex)) not in ex:
                    ex[(key, len(ex))] = (E, p, X, C, sorted(R), d, [(a, b, abs(x-a), abs(a-b)) for a, b in legs])
print(shapes)
for kk, v in list(ex.items())[:10]: print(kk, v)
