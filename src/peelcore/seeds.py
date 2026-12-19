import re,sys,ast
from mincore import *
def analyse(a,b,L,seed):
    n,par,cls=DAB(a,b,L); sv=Solver(n,par,cls)
    S=set(seed); pos={v:i for i,v in enumerate(seed)}
    E=[(pos[v],pos[q]) for v in seed for q in sv.nbr[v] if q in S and v<q]
    deg=[sum(1 for e in E if i in e) for i in range(len(seed))]
    m=len(seed)
    sortedgaps=0; inner=0
    for g in range(1,m):  # gap between slot g-1 and g
        cr=sorted(abs(i-j) for i,j in E if min(i,j)<g<=max(i,j))
        k=len(cr)
        if cr==list(range(m-k,m)): sortedgaps+=1
    isp = max(deg)<=2
    brs=sorted((min(e),max(e)) for e in E)
    return m,"path" if isp else "degs"+str(sorted(deg,reverse=True)),sortedgaps,m-1,brs
if __name__=="__main__":
    seen={}
    for f in sys.argv[1:]:
        for l in open(f):
            w=l.split()
            if len(w)<6 or w[5]=='2' or w[4]!='core': continue
            a,b,L=map(int,w[:3]); sd=ast.literal_eval(l[l.index('seed')+5:l.rindex(' ')])
            r=analyse(a,b,L,sd)
            print(f"D({a},{b})+{L} n={3+a+b+L} core={r[0]} {r[1]} sorted_inner_gaps={r[2]}/{r[3]} brackets={r[4]}")
