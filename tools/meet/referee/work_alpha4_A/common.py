# letter -> leaf counts of its branches (from the text of DEG4.md, Words)
P=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
BR={str(i):P[i] for i in range(10)}
BR.update(a=(1,),b=(2,),c=(3,),d=(0,),e=())
def build(word, cap):
    """nodes in row order; returns (n, edges, first spine node, last spine node)"""
    E=[]; n=0; first=last=None
    if cap: n=1
    for ch in word:
        s=n; n+=1
        if last is None:
            first=s
            if cap: E.append((0,s))
        else: E.append((last,s))
        last=s
        for k in BR[ch]:
            c=n; n+=1; E.append((s,c))
            for _ in range(k): E.append((c,n)); n+=1
    return n,E,first,last
def alpha_ok(n,E,num):
    """num = own numbers. True iff colours numbered 0.. and edge sums are 0..n-2"""
    col=[None]*n; adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if col[v] is None: col[v]=1-col[u]; st.append(v)
            elif col[v]==col[u]: return None
    if len(E)!=n-1 or None in col: return None
    A=[num[i] for i in range(n) if col[i]==0]; B=[num[i] for i in range(n) if col[i]==1]
    if sorted(A)!=list(range(len(A))) or sorted(B)!=list(range(len(B))): return None
    if sorted(num[u]+num[v] for u,v in E)!=list(range(n-1)): return None
    return col,(len(A),len(B))
