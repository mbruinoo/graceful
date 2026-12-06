# dfs33.py -- independent exhaustive search (no SAT) for rule-33 builds of S(K,2,M), with optional label restrictions,
# used to cross-check NONE answers of the guided SAT searches on small cases.  Rule 33 as in ../../folds/verify_rule.py.
# usage: dfs33.py K M [CENTRE|-1] [MIDLO MIDHI HUBLO HUBHI]   (labels 0..m; -1 = free)
import sys
sys.setrecursionlimit(100000)
def search(K,M,C=-1,mlo=-1,mhi=-1,hlo=-1,hhi=-1):
    m=K*(M+2); n=m+1
    okc=lambda l: C<0 or l==C
    okm=lambda l: mlo<0 or mlo<=l<=mhi
    okh=lambda l: hlo<0 or hlo<=l<=hhi
    okt={'C':okc,'m':okm,'h':okh,'l':lambda l:True}
    # needs: what a placed vertex still has to attach, given the type of the vertex it was reached from
    def needs(typ,frm):
        if typ=='C': return (('m',K-1 if frm=='m' else K),)
        if typ=='m': return (('h',1),) if frm=='C' else (('C',1),)
        if typ=='h': return (('l',M),) if frm=='m' else (('l',M-1),('m',1))
        if typ=='l': return () if frm=='h' else (('h',1),)
    # counts of each type still unplaced (to forbid placing too many)
    tot={'C':1,'m':K,'h':K,'l':K*M}
    par={}; used=[False]*n; need={}; holes=set(); left=dict(tot); lab={}
    failed=set(); nodes=[0]
    def key(): return (tuple(used),frozenset(holes),tuple(sorted((c,lab[c],v) for c,v in need.items())),tuple(sorted(left.items())))
    def rec(t):
        if t==0: return True
        nodes[0]+=1
        k=key()
        if k in failed: return False
        # runs
        cand=[]
        if holes:
            for hcell in {min(holes),max(holes)}: cand.append((hcell,None))
        # gap: unused cells not holes
        free=[c for c in range(n) if not used[c] and c not in holes]
        if free:
            lo,hi=free[0],free[-1]
            assert hi-lo+1==len(free)
            for x in {lo,lo+1,hi-1,hi}:
                if lo<=x<=hi: cand.append((x,(lo,hi)))
        for x,run in cand:
            for y in (x-t,x+t):
                if not(0<=y<n and used[y] and need.get(y)): continue
                newhole=None
                if run:
                    lo,hi=run; r=(x-lo) if y>x else (hi-x); c=(hi-lo)-r
                    if r>=1 and c>=1:
                        if r==1: newhole=x-1 if y>x else x+1
                        elif c==1: newhole=x+1 if y>x else x-1
                        else: continue
                for i,(typ,cnt) in enumerate(need[y]):
                    if left[typ]==0 or not okt[typ](x): continue
                    ptyp=lab[y]
                    # apply
                    old=need[y]; nl=list(old); nl[i]=(typ,cnt-1); nl=tuple(z for z in nl if z[1]>0)
                    if nl: need[y]=nl
                    else: del need[y]
                    used[x]=True; holes.discard(x); lab[x]=typ; left[typ]-=1; par[x]=y
                    nx=needs(typ,ptyp)
                    if nx: need[x]=nx
                    if newhole is not None: holes.add(newhole)
                    if rec(t-1): return True
                    if newhole is not None: holes.discard(newhole)
                    need.pop(x,None); left[typ]+=1; del lab[x]; used[x]=False
                    if run is None: holes.add(x)
                    need[y]=old
        failed.add(k); return False
    pairs=[('C','m'),('m','C'),('m','h'),('h','m'),('h','l'),('l','h')]
    for a,b in pairs:
        if not(okt[a](0) and okt[b](m)): continue
        used[0]=used[m]=True; lab={0:a,m:b}; left=dict(tot); left[a]-=1; left[b]-=1
        need.clear(); holes.clear()
        for c,(t1,t2) in ((0,(a,b)),(m,(b,a))):
            nx=needs(t1,t2)
            if nx: need[c]=nx
        globals()['left_']=left
        # rebind closures
        res=rec_wrap(rec,left,lab,m)
        if res: return True,nodes[0],(dict(lab),dict(par))
        used[0]=used[m]=False
    return False,nodes[0],None
def rec_wrap(rec,left,lab,m):
    return rec(m-1)
if __name__=='__main__':
    a=list(map(int,sys.argv[1:])); a+=[-1]*(7-len(a))
    r,nodes,lab=search(*a)
    if r:   # independent re-check: tree on the cells, isomorphic to S(K,2,M), replayed by the folds checker
        import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','folds'))
        import lib; from verify_rule import obeys; import gen_stems
        typ,par=lab; K,M=a[0],a[1]; n=K*(M+2)+1
        E=[(c,p) for c,p in par.items()]+[(0,n-1)]
        adj=[[] for _ in range(n)]
        for u,v in E: adj[u].append(v); adj[v].append(u)
        E2=gen_stems.stems(K,2,M); adj2=[[] for _ in range(n)]
        for u,v in E2: adj2[u].append(v); adj2[v].append(u)
        assert lib.canon(adj)==lib.canon(adj2)
        st=lib.replay(n,E,[c+1 for c in range(n)]); assert obeys(n,st,33)[0]
    print('FOUND' if r else 'NONE',sys.argv[1:],'nodes',nodes)
