# Referee FF, part 2: A=3 cores of a3bool: own hypothesis checker, own tree check for S(J,3,M), identities of REPORT 3.1-3.3.
import json, collections, sys
D='/home/user/graceful/src/attack2/explore/a3bool/'
def load(fn): return [json.loads(l) for l in open(D+fn)]
def hyp(core,J,A=3,q=2):
    """README Lemma 22.1 hypotheses, hub on top (A odd). returns (T,B,s,K) or raises"""
    stems=[]
    for path,leaves,delta in core:
        u1,b2,h=path; stems.append((u1,b2,h,[(bool(t),c) for t,c in leaves],delta))
    assert len(stems)==J and all(len(s[3])==q for s in stems)
    top=[]; bot=[]
    for u1,b2,h,lv,dl in stems:
        top+=[u1,h]; bot+=[b2]
        for t,c in lv: (top if t else bot).append(c)
    T=len(top); B=J*(A+q)-T
    s=sum(1 for st in stems for t,c in st[3] if t)           # same side as hub (top)
    K=J*(A+q)-s
    assert sorted(top)==list(range(T)),'T'
    assert sorted(bot)==list(range(1,B+1)),'B'
    S=sorted(abs(h-c) for u1,b2,h,lv,dl in stems for t,c in lv if t); assert S==list(range(1,s+1)),'S'
    Kl=[]
    for u1,b2,h,lv,dl in stems:
        Kl+=[u1,u1+b2,b2+h]+[h+c for t,c in lv if not t]
    assert sorted(Kl)==list(range(K)),'K'
    assert sorted(st[4] for st in stems)==list(range(s+1,s+J+1)),'P-delta'
    assert sorted(st[2]+st[4] for st in stems)==list(range(T,T+J)),'P-hub'
    for u1,b2,h,lv,dl in stems:
        assert h>u1,'O3'
        for t,c in lv:
            if not t: assert c>b2,'Of'
    return T,B,s,K
def build(core,J,M,A=3,q=2):
    T,B,s,K=hyp(core,J)
    m=J*(A+M); R=M-q; edges=[]
    for path,leaves,delta in core:
        u1,b2,h=path
        lab=lambda coord,top: (m-coord) if top else coord
        v1=lab(u1,True); v2=b2; v3=lab(h,True)
        edges+=[(0,v1),(v1,v2),(v2,v3)]
        for t,c in leaves: edges.append((v3,lab(c,bool(t))))
        for tt in range(R): edges.append((v3,lab(h+delta+J*tt,True)))
    return m,edges
def check_tree(m,edges,J,Msize):
    if len(edges)!=m: return 'edges'
    labs={x for e in edges for x in e}
    if labs!=set(range(m+1)): return 'labels'
    if sorted(abs(a-b) for a,b in edges)!=list(range(1,m+1)): return 'lengths'
    adj=collections.defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    seen={0};st=[0]
    while st:
        v=st.pop()
        for w in adj[v]:
            if w not in seen: seen.add(w);st.append(w)
    if len(seen)!=m+1: return 'connected'
    if len(adj[0])!=J: return 'centre deg'
    for w1 in adj[0]:
        p=[0,w1]
        for _ in range(2):
            if len(adj[p[-1]])!=2: return 'stem deg'
            p.append([x for x in adj[p[-1]] if x!=p[-2]][0])
        hub=p[-1]; lv=[x for x in adj[hub] if x!=p[-2]]
        if len(lv)!=Msize or any(len(adj[x])!=1 for x in lv): return 'hub'
    used=set()
    for a,b in sorted(edges,key=lambda e:-abs(e[0]-e[1])):
        n=(a in used)+(b in used)
        if used and n!=1: return 'growth'
        used.add(a);used.add(b)
    return None
def analyse(core,J):
    st=[(p[0],p[1],p[2],[(bool(t),c) for t,c in lv],dl) for p,lv,dl in core]
    typ=[]
    for u1,b2,h,lv,dl in st:
        nt=sum(t for t,c in lv); typ.append('TT' if nt==2 else 'BB' if nt==0 else 'TB')
    return st,typ
res=collections.Counter()
for fn in ('certs_hook.jsonl','certs_u0.jsonl'):
    for r in load(fn):
        J=r['J']; core=r['core']; assert r['A']==3 and r['q']==2
        T,B,s,K=hyp(core,J)
        st,typ=analyse(core,J)
        # tree check for M=2..8 (equal sizes)
        for M in range(2,9):
            m,e=build(core,J,M); err=check_tree(m,e,J,M)
            if err: print('TREE FAIL',fn,J,M,err); res['treefail']+=1
            else: res['tree ok']+=1
        # --- REPORT 3.1: top-layer lemma applicability: {u1}=[0,J-1]?
        u1s=sorted(x[0] for x in st); has_u1=(u1s==list(range(J)))
        info=[fn[6:-6],J,T==3*J,B==2*J,s==J,K==4*J,has_u1,dict(collections.Counter(typ))]
        # 3.3 identities
        Su1=sum(x[0] for x in st); Sb=sum(x[1] for x in st); Sh=sum(x[2] for x in st)
        assert Sh==2*J*J-J
        Sbl=sum(c for x in st for t,c in x[3] if not t)
        # general identity: 2Su1+Sb = 2J^2-J + sum_TT h - sum_BB h
        TTh=sum(x[2] for x,ty in zip(st,typ) if ty=='TT'); BBh=sum(x[2] for x,ty in zip(st,typ) if ty=='BB')
        id1= 2*Su1+Sb == 2*J*J-J+TTh-BBh
        id2=None
        if all(ty=='TB' for ty in typ):
            lb=[c for x in st for t,c in x[3] if not t]
            id2= (sum(lb)-Sb)==4*Su1-2*J*J+3*J
        # 3.1 top shift
        if has_u1:
            Hp={x[2]-(J-1):i for i,x in enumerate(st)}
            Hs=sorted(Hp); assert len(Hs)==J and 1<=Hs[0] and Hs[-1]<=2*J
            d=[x[4]-J for x in st]; e=[x[2]-(J-1)+x[4]-J for x in st]
            ok_d=sorted(d)==list(range(1,J+1)); ok_e=sorted(e)==list(range(J+1,2*J+1))
            tl={}   # t(h') and leaves in A=2 coordinates
            tcount={}; leaves_top=[]
            for x in st:
                hp=x[2]-(J-1); tl[hp]=[c-(J-1) for t,c in x[3] if t]; leaves_top+=tl[hp]
            ok_cells=sorted(leaves_top)==sorted(set(range(1,2*J+1))-set(Hs))
            ok_len=sorted(abs(hp-f) for hp,fs in tl.items() for f in fs)==list(range(1,J+1))
            Dl=sum(hp for hp,fs in tl.items() if len(fs)==2)-sum(hp for hp,fs in tl.items() if len(fs)==0)
            par=(Dl-J*(J-1)//2)%2==0
            # bottom puzzle condition: {u+b} U {b+h'+J-1} U {h'+J-1+l} = [J,4J-1]
            vals=[]
            for x in st:
                vals+=[x[0]+x[1], x[1]+x[2]]+[x[2]+c for t,c in x[3] if not t]
            ok_pz=sorted(vals)==list(range(J,4*J))
            Sb_id= (Sb==J*J+Dl)
            info+=[('d ok',ok_d,'e ok',ok_e,'cells',ok_cells,'lens',ok_len,'parity',par,'Delta',Dl,'puzzle',ok_pz,'Sb=J^2+Delta',Sb_id)]
            res['top ok']+= all([ok_d,ok_e,ok_cells,ok_len,par,ok_pz,Sb_id])
            res['top bad']+= not all([ok_d,ok_e,ok_cells,ok_len,par,ok_pz,Sb_id])
        info+=[('id1',id1,'id2(TB)',id2)]
        res['id1 ok']+=id1; res['id1 bad']+=not id1
        if id2 is not None: res['id2 ok']+=id2; res['id2 bad']+=not id2
        print(info)
print(dict(res))
