# small.py t.. : block (K,t), legs of 2 only, for every K below the first K of the patches in table.jsonl (all residues): a filling, or 'none' (exact) or 'open'.  -> small.txt
import sys,json; from cp import fill
from concurrent.futures import ProcessPoolExecutor
def go(a):
    t,K=a
    if 3*t>2*K+2: return t,K,'none' if K<=10 and fill(K,t,[(t+1,t+K)],None,limit=60,nocentretop=False) is False or t>K else 'not searched'
    n=2*K+2*t+1
    for w in (8,12,16,20):                                      # first: keep the nest except near the low end and the centre
        W=[(t+1,2*t+w),(n//2-w-t//2,n//2)]
        if K>22 and W[0][1]<W[1][0]:
            f=fill(K,t,W,None,limit=6,nocentretop=False)
            if f:
                low=lambda i:any(a<=i<=b for a,b in W); return t,K,f+[(i,n-i) if i%2==0 else (n-i,i) for i in range(t+1,t+K+1) if not low(i)]
    for w,g in ((6,8),(5,12),(8,8),(10,8)):                      # then: windows at the fractions z/g as well, lengths of different zones may mix
        W=[(t+1,2*t+w)]+[(n*z//g-w//2,n*z//g+w//2) for z in range(1,g//2)]+[(n//2-w-t//2,n//2)]
        if K>40 and all(W[i][1]<W[i+1][0] for i in range(len(W)-1)):
            f=fill(K,t,W,None,limit=12,nocentretop=False)
            if f: return t,K,f+[(i,n-i) if i%2==0 else (n-i,i) for i in range(t+1,t+K+1) if not any(a<=i<=b for a,b in W)]
    for sd in (1,2,3):
        f=fill(K,t,[(t+1,t+K)],None,limit=25,nocentretop=False,seed=sd)
        if f: return t,K,f
    return t,K,'open'
if __name__=='__main__':
    P=[(r['t'],r['K'],r['T']) for r in map(json.loads,open('table.jsonl'))]
    top={t:max(K for u,K,T in P if u==t) for t in range(2,10)}
    import os; done={tuple(json.loads(l)[:2]) for l in open('small.txt')} if os.path.exists('small.txt') else set()
    J=[(t,K) for t in map(int,sys.argv[1:]) for K in range(1,top[t]) if not any(u==t and K>=k and (K-k)%T==0 for u,k,T in P)]
    with ProcessPoolExecutor(4) as ex, open('small.txt','a') as o:
        for x in ex.map(go,[j for j in J if j not in done]): o.write(json.dumps(x,separators=(',',':'))+'\n'); o.flush()
