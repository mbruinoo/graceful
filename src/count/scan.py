# families with v of degree d, one or two hubs of k (and j) leaves; every node p. python3 scan.py d kmax | ./out/hub
import sys, itertools
from mono import parse,enc
d=int(sys.argv[1]);K=range(int(sys.argv[2]),int(sys.argv[3])+1)
big=['(%s)','((%s))','(()(%s))','((%s)(%s))','(((%s)))','(%s(()))','((())(%s))']; small=['()','(())','(()())','((()))']
def marks(t):
    x=parse(t);out=set()
    def w(y,dep):
        if dep: y[0]=True; out.add(enc(x)); y[0]=False
        for c in y[1]: w(c,dep+1)
    w(x,0); return out
for k in K:
    for b in big:
        for r in itertools.combinations_with_replacement(small,d-1):
            if sum(x.count('(')-1 for x in r)>int(sys.argv[4]): continue
            for m in sorted(marks('('+b.replace('%s','()'*k)+''.join(r)+')')): print(m)
