# nest.py: smallest line where two leaves peel alone but their brackets cross.  usage: python3 nest.py
import sys; sys.argv=['x','3','0']
exec(open('big.py').read().split('sc = bad')[0])
def lines(m,d,E,r):
    if d==0: yield E; return
    for a in range(m-d):
        if r[a]!=r[a+d]:
            yield from lines(m,d-1,E+[(a,a+d)],[r[a] if z==r[a+d] else z for z in r])
for m in range(4,9):
    for E in lines(m,m-1,[],list(range(m))):
        one=[(l,par(E,l)) for l in leaves(E,m) if ok(out(E,(l,)),m-1)]
        for l,z in one:
            for p,q in one:
                if abs(l-z)>abs(p-q) and not (min(l,z)<=min(p,q) and max(p,q)<=max(l,z)): print(m,E,'a',l,z,'b',p,q); sys.exit()
