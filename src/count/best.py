# for each T (n+1 nodes): over leaves y not on v, best share / count of T-y ready at parent of y.   python3 best.py n
import sys; from an import *; from mono import parse,enc
def T_of(p): # add leaf at mark, unmark
    i=p.index('['); d=0
    x=parse(p)
    def g(x):
        if x[0]: x[1].append([False,[]]); x[0]=False; return True
        return any(g(c) for c in x[1])
    g(x); return enc(x)
n=int(sys.argv[1]); B={}
LT={r['t']:r['L'] for r in load(n+1)}
def md(t):
    d=[];b=0
    for c in t:
        if c=='(':
            if d: d[-1]+=1
            d.append(0 if not d else 1)
        else: b=max(b,d.pop())
    return b
for r in load(n):
    if r['dep']==0: continue
    t=T_of(r['p']); B.setdefault(t,[]).append((r['R']/r['L'],r['I'],r['L'],r['p']))
for name,sel in (('v largest',lambda t,d:d==md(t)),('v largest, no leaf on v',lambda t,d:d==md(t) and vleaf(t)==0),('deg v>=4',lambda t,d:d>=4),('deg v>=4, no leaf on v',lambda t,d:d>=4 and vleaf(t)==0),('deg v=4',lambda t,d:d==4)):
    q=[]
    for t,b in B.items():
        d=0;dv=0
        for c in t:
            if c=='(': d+=1; dv+=d==2
            else: d-=1
        if sel(t,dv): q.append((t,b))
    if not q: continue
    s=min(q,key=lambda e:max(x[0] for x in e[1])); c=min(q,key=lambda e:max(x[1] for x in e[1])); w=min(q,key=lambda e:min(x[1] for x in e[1])); a=min(q,key=lambda e:sum(x[1] for x in e[1])/LT.get(e[0],1e9))
    print(n+1,name,len(q),'| best share, worst T: %.2f %s'%(max(x[0] for x in s[1]),s[0]),'| best count: %d %s'%(max(x[1] for x in c[1]),c[0]),'| worst count: %d %s'%(min(x[1] for x in w[1]),min(w[1],key=lambda x:x[1])[3]),'| peels per line of T, least %.3f %s'%(sum(x[1] for x in a[1])/LT[a[0]],a[0]))
