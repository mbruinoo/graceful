"""Section 3 equivalence, rows (T',v,p): v on 0 with degree >= 3 before and after, p no leaf before and after, y never left of slot 0.
'loose' = L' ready, z off, L'-z ready through any gap;  'strict' = y and z both come off one line of T."""
from equiv import *
def canonrow(E,p):
    nb=defaultdict(list)
    for a,b in E: nb[a].append(b); nb[b].append(a)
    def f(u,w): return ('[' if u==p else '(')+''.join(sorted(f(c,u) for c in nb[u] if c!=w))+(']' if u==p else ')')
    return f(0,None),nb
def job(m):
    loose=set();strict=set();allr=set();C=Counter();first=None
    for E in lines(m):
        pos={i:i for i in range(m)}; _,nb=canonrow(E,None)
        if len(nb[0])<3: continue
        cz=[z for z in range(1,m) if len(nb[z])==1 and clean(pos,E,{z})]
        for p in range(1,m):
            if len(nb[p])<2: continue
            r=canonrow(E,p)[0]; allr.add(r); G=[g for g in gaps(pos,E,p) if g[0]]
            for z in cz if G else []:
                w=nb[z][0]
                if (w==p and len(nb[p])==2) or (w==0 and len(nb[0])==3): continue
                q,F=remove(pos,E,{z}); G2=[g for g in gaps(q,F,p) if g[0]]
                if not G2: continue
                loose.add(r); C['loose']+=1
                if any(clean(a,b,{z}) for _,a,b in G): strict.add(r); C['strict']+=1
                elif first is None: first=(E,'p',p,'z',z,'gaps of L',[g[0] for g in G],'gaps of L-z',[g[0] for g in G2],r)
    return m,len(allr),len(allr-loose),len(allr-strict),sorted(loose-strict),C,first
if __name__=='__main__':
    with Pool(4) as po:
        for m,a,l,s,d,C,f in po.imap(job,range(5,int(sys.argv[1])+1)): print(m,'rows with a line',a,'not reached loose',l,'strict',s,'rows only loose',d[:5],dict(C),'smallest line where they differ',f,flush=True)
