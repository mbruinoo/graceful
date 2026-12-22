"""Which members of Theorem 1's family does a result from the literature cover?  usage: known.py N
All distinct trees of the family on at most N nodes; each is held against the classes below (all hypotheses are tested on the tree itself).
Computer verifications of all small trees are left out on purpose here (see the report)."""
import sys
from functools import lru_cache
from itertools import combinations
from collections import Counter
from spine_ref import tree
B=["()","(())","(()())","((()))","((())())","((()()))","(((())))","(()()())"]
def adj(par):
    A=[[] for _ in par]
    for i,q in enumerate(par):
        if q is not None:A[i].append(q);A[q].append(i)
    return A
def code(A,r,q=-1):return '('+''.join(sorted(code(A,x,r) for x in A[r] if x!=q))+')'
def dist(A,r):
    d={r:0};Q=[r]
    for x in Q:
        for y in A[x]:
            if y not in d:d[y]=d[x]+1;Q.append(y)
    return d
def diam(A):return max(max(dist(A,v).values()) for v in range(len(A)))
def canon(A):
    e=[max(dist(A,v).values()) for v in range(len(A))];return min(code(A,v) for v in range(len(A)) if e[v]==min(e))
def strip(A,S):return {v for v in S if sum(x in S for x in A[v])>1}
def cat(A,S=None,k=1):
    """k-distant: k rounds of removing leaves leave a path (or nothing)"""
    S=set(range(len(A))) if S is None else set(S)
    for _ in range(k):S=strip(A,S)
    return all(sum(x in S for x in A[v])<=2 for v in S)
def matching(A,S):
    """perfect matching of the forest on S, as a dict, or None"""
    S=set(S);M={}
    while S:
        v=next((v for v in S if sum(x in S for x in A[v])<=1),None);n=[x for x in A[v] if x in S]
        if not n:return None
        M[v]=n[0];M[n[0]]=v;S-={v,n[0]}
    return M
def sub(A,S):
    S=sorted(S);ix={v:i for i,v in enumerate(S)};return [[ix[x] for x in A[v] if x in ix] for v in S],ix
def contree(A,M):
    c={};k=0
    for v in range(len(A)):
        if v not in c:c[v]=c[M[v]]=k;k+=1
    C=[set() for _ in range(k)]
    for v in range(len(A)):
        for x in A[v]:
            if c[x]!=c[v]:C[c[v]].add(c[x])
    return [sorted(s) for s in C]
@lru_cache(None)
def zero(c,lim=0):
    """has the rooted tree a graceful labeling with its root at 0 (own search; used only for trees of diameter <= 4, where van Bussel's theorem decides it)"""
    par=[];st=[]
    for ch in c:
        if ch=='(':par.append(st[-1] if st else None);st.append(len(par)-1)
        else:st.pop()
    n=len(par);lab=[0]*n
    k=[0]
    def go(i,us,ln):
        if i==n:return True
        k[0]+=1
        if lim and k[0]>lim:return False
        q=lab[par[i]]
        for x in range(1,n):
            if not us>>x&1 and not ln>>abs(x-q)&1:
                lab[i]=x
                if go(i+1,us|1<<x,ln|1<<abs(x-q)):return True
        return False
    return go(1,1,1)
@lru_cache(None)
def alpha(c,lim=0):
    """has the rooted tree a line with a throat and its root on slot 0 (then, turned round, also beside the throat)?  Own search: an alpha-labeling with the root at 0"""
    par=[];st=[];col=[]
    for ch in c:
        if ch=='(':par.append(st[-1] if st else None);col.append(len(st)%2);st.append(len(par)-1)
        else:st.pop()
    n=len(par);p=col.count(0);lab=[0]*n
    k=[0]
    def go(i,us,ln):
        if i==n:return True
        k[0]+=1
        if lim and k[0]>lim:return False
        q=lab[par[i]]
        for x in (range(p,n) if col[i] else range(1,p)):
            if not us>>x&1 and not ln>>abs(x-q)&1:
                lab[i]=x
                if go(i+1,us|1<<x,ln|1<<abs(x-q)):return True
        return False
    return go(1,1,1)
def named0(R,u):
    """published labelings with u at 0: diameter <= 4 (van Bussel's theorem; decided by search), paths (Rosa), spiders with centre u and at most one leg longer than 2
    (Shan-Zhong Thm 4) or legs differing by at most 1 (Bahls-Lake-Wertheim), caterpillars at a node of largest eccentricity or next to one (Rosa)"""
    if all(len(x)<=2 for x in R):return True
    if diam(R)<=4:return zero(code(R,u))
    if all(len(R[v])<=2 for v in range(len(R)) if v!=u):
        d=dist(R,u);l=[d[v] for v in d if len(R[v])==1 and v!=u]
        if sum(x>2 for x in l)<=1 or max(l)-min(l)<=1:return True
    e=[max(dist(R,v).values()) for v in range(len(R))]
    return cat(R) and (e[u]==max(e) or any(e[x]==max(e) for x in R[u]))
def glue(A,wide=False):
    """Hrnciar-Haviar corollary of Huang-Kotzig-Rosa: a tree with u at 0, and a caterpillar glued on by a node of largest eccentricity or a neighbour of one.
    wide (= step limit): any two parts for which my own search finds the labelings the lemma asks for (not a published list, a yardstick)"""
    for u in range(len(A)):
        br=[]
        for x in A[u]:
            S={x};Q=[x]
            for y in Q:
                for z in A[y]:
                    if z!=u and z not in S:S.add(z);Q.append(z)
            br.append(S)
        for k in range(1,len(br)):
            for c in combinations(range(len(br)),k):
                H,i=sub(A,set().union({u},*[br[j] for j in c]))
                if wide:
                    R,j=sub(A,set().union({u},*[br[x] for x in range(len(br)) if x not in c]))
                    if alpha(code(H,i[u]),wide) and zero(code(R,j[u]),wide):return True
                    continue
                if not cat(H):continue
                e=[max(dist(H,v).values()) for v in range(len(H))];D=max(e)
                if not(e[i[u]]==D or any(e[x]==D for x in H[i[u]])):continue
                R,i=sub(A,set().union({u},*[br[j] for j in range(len(br)) if j not in c]))
                if named0(R,i[u]):return True
    return False
def product(A):
    """Stanton-Zarnke, Koh-Rogers-Tan: every node of a caterpillar S replaced by a copy of one rooted tree (Delta), one end node of S possibly left alone (Delta+1)"""
    n=len(A)
    def parts(k,alone):
        # cut into connected parts of k nodes ('alone' is a part of its own)
        size={};cut=[]
        def go(v,q):
            s=1
            for x in A[v]:
                if x!=q:
                    t=go(x,v)
                    if t==k:cut.append((v,x))
                    else:s+=t
            return s
        r=0 if alone is None else alone
        if go(r,-1)!=(k if alone is None else 1):return None
        C={frozenset(e) for e in cut};comp={};c=0
        for v in range(n):
            if v not in comp:
                comp[v]=c;Q=[v]
                for y in Q:
                    for z in A[y]:
                        if z not in comp and frozenset((y,z)) not in C:comp[z]=c;Q.append(z)
                c+=1
        port={};S=[[] for _ in range(c)]
        for v,x in cut:
            for a,b in((v,x),(x,v)):
                if port.setdefault(comp[a],a)!=a:return None
                S[comp[a]].append(comp[b])
        kinds=set()
        for i in range(c):
            if alone is not None and comp[alone]==i:continue
            P,ix=sub(A,[v for v in range(n) if comp[v]==i]);kinds.add(code(P,ix[port[i]]))
        if len(kinds)!=1 or not cat(S):return None
        if alone is not None:
            e=[max(dist(S,v).values()) for v in range(c)];u=comp[alone]
            if not(e[u]==max(e) or any(e[x]==max(e) for x in S[u])) or not zero(kinds.pop()):return None
        return True
    return any(n%k==0 and parts(k,None) for k in range(2,n//2+1)) or any((n-1)%k==0 and any(parts(k,u) for u in range(n)) for k in range(2,(n-1)//2+1))
def subdivision(A):
    """Burzio-Ferrarese: every edge of a graceful tree (here a caterpillar, a tree of diameter <= 5 or a spider) replaced by a path of k edges"""
    b=[v for v in range(len(A)) if len(A[v])!=2]
    for k in range(2,len(A)):
        if (len(A)-1)%k:continue
        d=dist(A,b[0]);keep=[v for v in d if d[v]%k==0]
        if any(v not in keep for v in b):continue
        S,_=sub(A,[]);ix={v:i for i,v in enumerate(keep)};S=[[] for _ in keep]
        for v in keep:
            dv=dist(A,v)
            S[ix[v]]=[ix[w] for w in keep if dv[w]==k]
        if cat(S) or diam(S)<=5 or sum(len(x)>2 for x in S)<=1:return True
    return False
def firecracker(A):
    """a path with one leaf of a star identified with each of its nodes"""
    n=len(A)
    for a in range(n):
        for b in range(n):
            # the path from a to b
            p=[b];d=dist(A,a)
            while p[-1]!=a:p.append(next(x for x in A[p[-1]] if d[x]==d[p[-1]]-1))
            P=set(p);ok=True
            for v in p:
                o=[x for x in A[v] if x not in P]
                if len(o)!=1 or any(len(A[y])>1 for y in A[o[0]] if y!=v):ok=False;break
            if ok:return True
    return False
def central(A):
    """central path of a lobster of diameter >= 5 (Mishra-Panigrahi): a longest path less two nodes at each end"""
    v=max(dist(A,0),key=dist(A,0).get);d=dist(A,v);w=max(d,key=d.get);p=[w]
    while p[-1]!=v:p.append(next(x for x in A[p[-1]] if d[x]==d[p[-1]]-1))
    return p[2:-2]
def lobes(A,p):
    """for each spine node the multiset of the leaf numbers of its branches that are not single leaves"""
    return [Counter(len(A[x])-1 for x in A[v] if x not in p and len(A[x])>1) for v in p]
def ghosh(A,p):
    """pairwise similar, all essentially odd or with a leaf on each essentially even node (Thm 4.2, Cor 4.3); pairwise trivially balanced (Cor 4.14).  Both directions."""
    L=lobes(A,set(p));leaf=[any(len(A[x])==1 for x in A[v]) for v in p]
    # a lobster may be read along p, or p with one more node at either end; only p itself is tried
    r=len(p)
    for q in(1,-1):
        M=L[::q];lf=leaf[::q]
        if all(M[i]==M[i+1] for i in range(0,r-1,2)):
            if all(sum(M[i].values())%2==1 or not M[i] or lf[i] for i in range(r)):return True
            if r%2==0:return True
    return False
def even_spine(A,p):
    """necessary for the tables of Mishra-Panigrahi and for Wang et al., as described in Math. Bohem. 135 (2010) p. 258: all central nodes but one end have even degree"""
    return all(len(A[v])%2==0 for v in p[1:]) or all(len(A[v])%2==0 for v in p[:-1])
def classes(A):
    n=len(A);o=[];lv=sum(len(x)==1 for x in A);lob=cat(A,None,2)
    if cat(A):return ['caterpillar']
    if diam(A)<=5:o.append('diameter<=5')
    if lv<=4:o.append('<=4 leaves')
    if sum(len(x)>2 for x in A)<=1:o.append('spider')
    d=dist(A,0);c=sum(x%2 for x in d.values())
    if min(c,n-c)<=4:o.append('<=4 of one colour')
    M=matching(A,range(n)) if n%2==0 else None
    if M:
        C=contree(A,M)
        if cat(C) or diam(C)<=5 or sum(len(x)>2 for x in C)<=1 or sum(len(x)==1 for x in C)<=4:o.append('perfect matching')
    if lob and n%2 and any(matching(A,set(range(n))-{v}) for v in range(n)):o.append('almost perfect matching')
    if product(A):o.append('product')
    if subdivision(A):o.append('subdivision')
    if firecracker(A):o.append('firecracker')
    if glue(A):o.append('gluing')
    if lob and diam(A)>5:
        p=central(A)
        if ghosh(A,p):o.append('Ghosh')
        if even_spine(A,p):o.append('even central path (perhaps)')
    if lob and max(map(len,A))<=3:o.append('subcubic lobster')
    if lob and max(map(len,A))<=4:o.append('lobster of degree<=4')
    if set(o)<=PRE|ISS|PER and (glue(A,3000) or glue(A,100000)):o.append('gluing, wide')
    return o
PRE={'subcubic lobster'};ISS={'lobster of degree<=4'};PER={'even central path (perhaps)'};WID={'gluing, wide'}
if __name__=='__main__':
    N=int(sys.argv[1]);z=[b.count('(') for b in B];T={}
    def go(w,k):
        if w:
            A=adj(tree(B,w)[0]);T.setdefault(k,{}).setdefault(canon(A),(tuple(w),A))
        for a in range(8):
            if k+z[a]<=N:go(w+[a],k+z[a])
    from multiprocessing import Pool
    pool=Pool(4);go([],0);first=[None]*5
    print('nodes: trees of the family | caterpillars | not matched by the older classes | .. nor by "perhaps" | .. nor by Younso (degree 3) | .. nor by the degree 4 claim | .. nor by gluing any two parts')
    for k in sorted(T):
        r=[0]*5;cats=0
        L=sorted(T[k].items())
        for (c,(w,A)),o in zip(L,pool.map(classes,[x[1][1] for x in L],chunksize=8)):
            o=set(o);cats+=o=={'caterpillar'}
            for i,X in enumerate((PRE|ISS|PER|WID,PRE|ISS|WID,ISS|WID,WID,set())):
                if not(o-X):
                    r[i]+=1
                    if first[i] is None:first[i]=(k,[])
                    if first[i][0]==k:first[i][1].append((' '.join(B[a] for a in w),'lobster' if cat(A,None,2) else '3-distant',sorted(o)))
        print(k,len(T[k]),cats,*r,sep=' | ',flush=True)
    for i,f in enumerate(first):
        print('column',i+3,'first at',f and f[0]);[print('   ',*x) for x in (f[1][:12] if f else [])]
