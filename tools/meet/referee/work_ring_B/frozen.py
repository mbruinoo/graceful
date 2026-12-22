"""Frozen growth (leaves only) of a leg on w: all graceful lines of trees on r<=RMAX slots WITH a throat. Compare 'v on slot 0 stays put' with free v."""
import sys
def lines(r):
    def go(l,E,p):
        if l==0:yield list(E);return
        for i in range(r-l):
            def f(x):
                while p[x]!=x:x=p[x]
                return x
            a,b=f(i),f(i+l)
            if a!=b:q=p[:];q[a]=b;yield from go(l-1,E+[(i,i+l)],q)
    yield from go(r-1,[],list(range(r)))
def ins(E,n,w,pin):
    for g in range(1 if pin else 0,n+1):
        F=[(a+(a>=g),b+(b>=g)) for a,b in E];x=w+(w>=g)
        if {b-a for a,b in F}|{abs(x-g)}==set(range(1,n+1)) and len({b-a for a,b in F})==n-1 and abs(x-g) not in {b-a for a,b in F}:yield F+[(min(x,g),max(x,g))],g
def longest(E,n,w,pin,cap=6):
    best=0;st=[(E,n,w,0)]
    while st:
        E,n,w,k=st.pop();best=max(best,k)
        if best>=cap:return cap
        st+= [(F,n+1,g,k+1) for F,g in ins(E,n,w,pin)]
    return best
from collections import Counter
C=Counter();first=None
for r in range(1,int(sys.argv[1])+1):
    for E in lines(r):
        lo=max([a for a,b in E],default=0);hi=min([b for a,b in E],default=1)
        if lo>=hi:continue
        for w in range(r):
            t=hi-1-w if w<hi else w-hi
            if r==1:t=0
            for pin in(1,0):
                k=longest(E,r,w,pin);C[pin,'depth0' if t==0 else 'end slot, depth>0' if w in(0,r-1) else 'inside, depth>0','for ever' if k==6 else 'at most 2' if k<=2 else k]+=1
                if not pin and t>0 and k==6 and not first:first=(r,E,w,t)
for k,x in sorted(C.items(),key=str):print('v stays on 0' if k[0] else 'v free',k[1:],x)
print('first free growth at depth>0:',first)
