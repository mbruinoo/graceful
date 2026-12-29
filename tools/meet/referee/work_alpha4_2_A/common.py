# letters: the leaf counts of the branches at a spine node, in table order
BR={'e':[],'d':[0],'a':[1],'b':[2],'c':[3],'0':[0,0],'1':[0,1],'2':[0,2],'3':[0,3]}
SZ={k:1+sum(1+x for x in v) for k,v in BR.items()}
def tree(kind,w,nums):
    """edges, and own number per node; colour = depth parity along the stretch. returns (colour, num, edges, first_spine, last_spine)"""
    col=[];num=[];E=[];it=iter(nums)
    def node(c,par):
        col.append(c);num.append(next(it))
        if par is not None:E.append((par,len(col)-1))
        return len(col)-1
    prev=None;first=None;c=0
    if kind=='T': prev=node(1,None);
    cap=0 if kind=='T' else None
    for ch in w:
        x=node(c,prev)
        if first is None:first=x
        for k in BR[ch]:
            v=node(1-c,x)
            for _ in range(k):node(c,v)
        prev=x;c=1-c
    assert next(it,None) is None
    return col,num,E,first,prev,cap
def is_sum(col,num,E):
    n=len(col)
    for k in (0,1):
        s=sorted(num[i] for i in range(n) if col[i]==k)
        if s!=list(range(len(s))):return False
    return len(E)==n-1 and sorted(num[a]+num[b] for a,b in E)==list(range(n-1)) and all(col[a]!=col[b] for a,b in E)
def alpha_ok(n,E,f):
    """from the definition: graceful with all edges across one cut"""
    if sorted(f)!=list(range(n)):return False
    if sorted(abs(f[a]-f[b]) for a,b in E)!=list(range(1,n)):return False
    return n<2 or max(min(f[a],f[b]) for a,b in E)<min(max(f[a],f[b]) for a,b in E)
def to_alpha(col,num):
    k=col.count(0)-1
    return [k-num[i] if col[i]==0 else k+1+num[i] for i in range(len(col))]
def read(path):
    for line in open(path):
        t=line.split()
        kind,a,w,q,flag=t[:5]
        yield kind,a,w,int(q),[int(x) for x in t[5:]]
