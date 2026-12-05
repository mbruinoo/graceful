# Referee N: written from REPORT.md section 1 text only.
# data: J,A,q,tau,beta, stems = list of (path[c1..cA], leaves[(same_bool,coord)], delta)
def hyp_check(J,A,q,tau,beta,stems,verbose=False):
    """Return list of failed hypothesis names (empty = all hold)."""
    bad=[]
    if tau+beta!=A+q: bad.append('tau+beta'); 
    if len(stems)!=J: bad.append('nstems')
    hub_top = (A%2==1)
    top=[];bot=[];same=[];co=[];sig=0;ds=[];hubv=[]
    for path,leaves,delta in stems:
        if len(path)!=A or len(leaves)!=q: bad.append('shape'); return bad
        for k,c in enumerate(path,1):
            (top if k%2==1 else bot).append(c)
        cA=path[-1]
        for s,c in leaves:
            hub_side_top=hub_top
            leaf_top = hub_top if s else (not hub_top)
            (top if leaf_top else bot).append(c)
            if s: same.append(abs(cA-c)); sig+=1
            else: co.append(cA+c)
        full=[0]+path
        for k in range(1,A+1): co.append(full[k-1]+full[k])
        ds.append(delta); hubv.append(cA+delta)
    sJ=sig                      # sigma*J = number of same-side leaves (need not be multiple of J)
    kJ=(A+q)*J-sig              # kappa*J
    if sorted(top)!=list(range(0,tau*J)): bad.append('T')
    if sorted(bot)!=list(range(1,beta*J+1)): bad.append('B')
    if sorted(same)!=list(range(1,sJ+1)): bad.append('S')
    if sorted(co)!=list(range(0,kJ)): bad.append('K')
    if sorted(ds)!=list(range(sJ+1,sJ+J+1)): bad.append('P-delta')
    row = list(range(tau*J,tau*J+J)) if hub_top else list(range(beta*J+1,beta*J+J+1))
    if sorted(hubv)!=row: bad.append('P-row')
    if not hyp_O(A,stems): bad.append('O')
    return bad

def hyp_O(A,stems):
    for path,leaves,delta in stems:
        for k in range(3,A+1):   # same-side path coords increase (k=2 vs c0=0 automatic: bottom coord>=1)
            if not path[k-1]>path[k-3]: return False
        if A>=2 and not path[1]>0: return False
        for s,c in leaves:
            if not s:
                prev = path[A-2] if A>=2 else 0
                if not c>prev: return False
    return True

def build(J,A,q,tau,beta,stems,M):
    """labelled tree: list of (label_u,label_v) edges, m"""
    m=J*(A+M); R=M-q
    assert R>=0
    hub_top=(A%2==1)
    lab=lambda top,c: m-c if top else c
    edges=[]
    for path,leaves,delta in stems:
        prev=0   # centre label 0
        for k,c in enumerate(path,1):
            l=lab(k%2==1,c); edges.append((prev,l)); prev=l
        hub=prev; cA=path[-1]
        for s,c in leaves:
            lt = hub_top if s else (not hub_top)
            edges.append((hub,lab(lt,c)))
        for t in range(R):
            edges.append((hub,lab(hub_top,cA+delta+J*t)))
    return edges,m

def canon_S(J,A,M):
    # independent canonical form of rooted S(J,A,M) from centre
    leaf='()'
    hub='('+leaf*M+')'
    p=hub
    for _ in range(A-1): p='('+p+')'
    return '('+p*J+')'

def direct_check(edges,m,J,A,M):
    """Return list of failures per tree-definition."""
    bad=[]
    n=m+1
    if len(edges)!=m: bad.append('edgecount'); return bad
    labs=set()
    for u,v in edges: labs.add(u);labs.add(v)
    if labs!=set(range(n)): bad.append('labels')
    if sorted(abs(u-v) for u,v in edges)!=list(range(1,m+1)): bad.append('lengths')
    if bad: return bad
    adj={i:[] for i in range(n)}
    for u,v in edges: adj[u].append(v);adj[v].append(u)
    # connectivity / rooted traversal from label 0
    par={0:None}; order=[0]
    for x in order:
        for y in adj[x]:
            if y not in par: par[y]=x; order.append(y)
    if len(order)!=n: bad.append('disconnected'); return bad
    # decrease away from 0
    for x in order[1:]:
        p=par[x]
        for y in adj[x]:
            if y!=p and not abs(x-y)<abs(x-p): bad.append('decrease'); return bad
    # growth by definition: edges of length>=k form a connected subtree for every k
    byl=sorted(edges,key=lambda e:-abs(e[0]-e[1]))
    comp={byl[0][0],byl[0][1]}
    for u,v in byl[1:]:
        if (u in comp)==(v in comp): bad.append('growth-order'); return bad
        comp.add(u);comp.add(v)
    # shape
    def canon(x):
        return '('+''.join(sorted(canon(y) for y in adj[x] if y!=par[x]))+')'
    import sys; sys.setrecursionlimit(10000)
    if canon(0)!=canon_S(J,A,M): bad.append('shape')
    return bad
