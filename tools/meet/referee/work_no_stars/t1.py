# referee A: Theorem 1 of NO_STARS.md, built from its table, checked from the definition
def build(K,N,leafs2=tuple(range(17,28))+(30,),edge=(20,15),lf1=tuple(range(8,20))):
    L=lambda i:('L',i); H=lambda j:('H',j)
    E=[(L(0),H(0))]+[(L(0),H(j)) for j in range(1,6)]+[(L(i),H(0)) for i in range(6,12)]
    cen=[L(0),H(0)]; leaves=[H(j) for j in range(1,6)]+[L(i) for i in range(6,12)]
    for k in range(K):
        q=3**k
        for r in range(q):
            c=L(4*q+r); cen.append(c)
            for t in lf1: E.append((c,H(t*q+r))); leaves.append(H(t*q+r))
            d=H(7*q+r); cen.append(d)
            for t in leafs2: E.append((L(t*q+r),d)); leaves.append(L(t*q+r))
            a,b=L(edge[1]*q+r),H(edge[0]*q+r); E.append((a,b)); cen+= [a,b]
    nodes=cen+leaves
    num=lambda x: x[1] if x[0]=='L' else N-x[1]
    vals=[num(x) for x in set(nodes)]
    res={}
    res['nodes_once']=len(set(nodes))==len(nodes)
    res['numbers_distinct']=len(set(vals))==len(vals) and min(vals)>=0 and max(vals)<=N
    res['sides_apart']=max(i for s,i in nodes if s=='L')+max(j for s,j in nodes if s=='H')<N
    ln=[abs(num(a)-num(b)) for a,b in E]
    res['lengths_distinct']=len(set(ln))==len(ln) and min(ln)>0
    places={N-l for l in ln}
    q=3**K
    want=set(range(12*q))|{12*q+j for j in range(1,q,2)}
    res['places_exact']=places==want and len(E)==len(want)
    res['count']=len(nodes)==14*q-1
    return res
if __name__=="__main__":
    for K in range(0,11):
        N=20*3**K
        r=build(K,N); print('K',K,'N',N,'ALL OK' if all(r.values()) else r,flush=True)
    for K in (1,2,3,5):
        for N in (20*3**K+1,10**7):
            assert all(build(K,N).values())
    print('controls (each should show a False)')
    for name,kw in [('leaf30->28',dict(leafs2=tuple(range(17,29)))),('edge low15->16',dict(edge=(20,16))),
                    ('edge (19,16)',dict(edge=(19,16))),('star1 leaves 7..18',dict(lf1=tuple(range(7,19))))]:
        print(name,[k for k,v in build(4,20*81,**kw).items() if not v])
    for K in (1,4,6):
        q=3**(K-1)
        for N in (52*q-1,52*q-2):
            print('K',K,'N',N,[k for k,v in build(K,N).items() if not v])
    for N in (17,16): print('K 0 N',N,[k for k,v in build(0,N).items() if not v])
