"""W2 with E's core: CP(m,u) core on P_mid=[t+u+2,2t-u+1] -> X_mid=[m+u+1,m+u+n].
Teeth = comb {m+1+2i} minus hole z_r, plus one extra tooth g*; find wing matchings."""
import sys
from wings import match
def cases(m,j,allg=False):
    u=2+3*j; t=2*m+1+u; n=t-2*u; R=3*t+2; mu=lambda r:R+1-r
    zr=m+3+2*j
    comb=[m+1+2*i for i in range(1,u+1)]; assert zr in comb
    WX=list(range(m+1,m+u+1))+list(range(m+t-u+1,m+t+1))
    free=list(range(1,u+2))+list(range(t+2,t+u+2))
    out=[]
    for g in free:
        teeth=[c for c in comb if c!=zr]+[g]
        Dw=[d for d in free if d!=g]
        s=match(teeth+[mu(x) for x in teeth],WX,Dw)
        if s: out.append((g,s))
        if out and not allg: break
    return out
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        for j in range(0,(m-1)//3+1):
            u=2+3*j
            if u>m+1 or 2*m+1+u>3*m: continue
            c=cases(m,j)
            print(m,'j',j,'k',4*m+7+6*j,[(g,sorted((p,x,p-x) for p,x in s.items())) for g,s in c][:1],flush=True)
