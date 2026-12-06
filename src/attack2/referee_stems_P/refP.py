"""Referee P: own generator / hypothesis checker / Lemma 22.1 construction / tree checker
for the claimed q=2, A=4 core, J odd >= 5.  Run: python3 -B refP.py"""
import sys
from collections import Counter

def F1(h, J):
    k=(J-1)//2; s=k//2
    # block A: hubs [k+1,k+s]; hub k+i (i=1..s) leaf: length 2j-1 -> hub up by one, leaf down by one;
    # leaves [s+1,2s], j-th hub (j=1..s) leaf = 2s+1-j  (hub k+j)  [length (k+j)-(2s+1-j)=2j-1 ok]
    if k+1<=h<=k+s: j=h-k; return 2*s+1-j
    if h==k+s+1: return 3*k+2+s
    if k+s+2<=h<=2*k+1: j=h-(k+s+1); return s+1-j   # C: hubs j=1..s, leaves [1,s] descending
    if h==2*k+2: return 3*k+2
    if 2*k+3<=h<=2*k+2+s: j=h-(2*k+2); return 4*k+3-j   # E: leaves [3k+3+s,4k+2], hub up leaf down
    if 2*k+s+3<=h<=3*k+1: j=h-(2*k+s+2); return 3*k+s+2-j  # F
    raise ValueError(h)

def R(h, J):
    """table R (J=4s+3): returns list of leaves."""
    k=(J-1)//2; s=(k-1)//2
    if k+1<=h<=k+s+1: return [2*k+1-h]
    if h==k+s+2: return [3*k+s+3]
    if k+s+3<=h<=2*k: return [2*k+2-h]
    if h==2*k+1: return [1,3*k+2]
    if h==2*k+2: return []
    if 2*k+3<=h<=2*k+s+2: return [6*k+5-h]
    if 2*k+s+3<=h<=3*k+1: return [6*k+4-h]
    raise ValueError(h)

def core(J, F1fun=None):
    """returns dict with stems [(u1,b2,u3,b4,delta,[leaves])], leaves are bottom coords"""
    F1fun = F1fun or F1
    k=(J-1)//2
    stems=[]
    for j in range(J):
        u1=J-1-j; b2=2*j+1; u3=2*J-1-j; b4=J+1+2*j; d=3*J-j
        h=k+1+j
        if J%4==1:
            t = 2*j if j<=k else 2*j-J
            odd=[2*J+1+2*t]
            ev=[2*F1fun(h,J)]
        else:
            if j<k: odd=[2*J+1+2*(2*j+1)]
            elif j==k: odd=[]
            elif j==k+1: odd=[2*J+1, 2*J+1+4]
            else: odd=[2*J+1+2*2*(j-k)]
            ev=[2*x for x in R(h,J)]
        stems.append((u1,b2,u3,b4,d,odd+ev))
    return stems

def rng(a,b): return list(range(a,b+1))

def hyps(J, stems, q=2, A=4):
    """check T,B,S,K,P,O; returns dict name->bool"""
    res={}
    tops=[x for st in stems for x in (st[0],st[2])]
    bots=[x for st in stems for x in (st[1],st[3])]
    sdeg=0
    leaves=[]; lens=[]
    for st in stems:
        for l in st[5]:
            bots.append(l); lens.append(abs(st[3]-l)); sdeg+=1
    ok_count = all(len(st[5])==q for st in stems)
    T=len(tops); tot=J*(A+q); B=tot-T; s=sdeg; K=tot-s
    res['count']=ok_count and len(bots)==B
    res['T']=sorted(tops)==rng(0,T-1)
    res['B']=sorted(bots)==rng(1,B)
    res['S']=sorted(lens)==rng(1,s)
    co=[]
    for st in stems:
        c=[0,st[0],st[1],st[2],st[3]]
        co+= [c[i-1]+c[i] for i in range(1,5)]
    res['K']=sorted(co)==rng(0,K-1)
    res['Pd']=sorted(st[4] for st in stems)==rng(s+1,s+J)
    res['Pc']=sorted(st[3]+st[4] for st in stems)==rng(B+1,B+J)
    res['O']=all(st[2]>st[0] and st[3]>st[1] for st in stems)
    return res

def build(J, stems, M, q=2, A=4):
    """Lemma 22.1: returns (edges as label pairs, root=0, m)"""
    R_=M-q; m=J*(A+M)
    edges=[]
    lab_top=lambda u:m-u
    for st in stems:
        u1,b2,u3,b4,d,lv=st
        path=[0,lab_top(u1),b2,lab_top(u3),b4]
        edges+=list(zip(path,path[1:]))
        for l in lv: edges.append((b4,l))
        for t in range(R_): edges.append((b4,b4+d+J*t))
    return edges,m

def tree_check(edges,m,J,A,M):
    """direct definition check; returns '' if ok else reason"""
    labs=Counter(x for e in edges for x in e)
    if set(labs)!=set(range(m+1)): return 'labels not 0..m'
    if len(edges)!=m: return 'edge count'
    L=sorted(abs(a-b) for a,b in edges)
    if L!=list(range(1,m+1)): return 'lengths not 1..m once'
    adj={i:[] for i in range(m+1)}
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    # connected + tree
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    if len(seen)!=m+1: return 'disconnected'
    # shape
    if len(adj[0])!=J: return 'centre degree'
    # lengths decreasing away from 0 + shape
    for c in adj[0]:
        prev=0; cur=c; plen=abs(c-0); depth=1
        while depth<A:
            nxt=[y for y in adj[cur] if y!=prev]
            if len(nxt)!=1: return 'stem branch'
            y=nxt[0]
            if abs(y-cur)>=plen: return 'not decreasing on stem'
            plen=abs(y-cur); prev,cur=cur,y; depth+=1
        ch=[y for y in adj[cur] if y!=prev]
        if len(ch)!=M: return 'hub degree'
        for y in ch:
            if adj[y]!=[cur]: return 'leaf not leaf'
            if abs(y-cur)>=plen: return 'leaf not shorter'
    return ''

if __name__=='__main__':
    Jmax=int(sys.argv[1]) if len(sys.argv)>1 else 401
    Mlist=[2,3,4,5,9,17]
    Mmax_J=int(sys.argv[2]) if len(sys.argv)>2 else 201
    bad=0; nh=0; nt=0
    for J in range(5,Jmax+1,2):
        st=core(J); h=hyps(J,st); nh+=1
        if not all(h.values()): bad+=1; print('HYP FAIL',J,[k for k,v in h.items() if not v])
        if J<=Mmax_J:
            for M in Mlist:
                e,m=build(J,st,M); r=tree_check(e,m,J,4,M); nt+=1
                if r: bad+=1; print('TREE FAIL',J,M,r)
    print('hyp cases',nh,'tree cases',nt,'failures',bad)
