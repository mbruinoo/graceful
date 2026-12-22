# lib.py : small helpers, written for this report.  Rooted trees as sorted nested strings; '[' ']' or '[]' '{}' mark nodes.
def seqs(n):                                   # rooted trees on n nodes, level sequences
    L=list(range(n))
    while 1:
        yield L
        p=n-1
        while p>=0 and L[p]<=1: p-=1
        if p<0: return
        q=p-1
        while L[q]!=L[p]-1: q-=1
        L=L[:p]+[0]*(n-p)
        for i in range(p,n): L[i]=L[i-(p-q)]
def parents(L):
    P=[-1]
    for i in range(1,len(L)):
        j=i-1
        while L[j]!=L[i]-1: j-=1
        P.append(j)
    return P
def code(P,mark,v=0):                          # mark: node -> bracket pair such as '[]'
    C=[[] for _ in P]
    for i in range(1,len(P)): C[P[i]].append(i)
    def g(u): m=mark.get(u,'()'); return m[0]+''.join(sorted(g(c) for c in C[u]))+m[1]
    return g(v)
def parse(s):                                  # parent list, and dict: bracket kind -> node
    P=[];st=[];M={}
    for c in s:
        if c in '([{':
            if c!='(': M[c]=len(P)
            P.append(st[-1] if st else -1); st.append(len(P)-1)
        else: st.pop()
    return P,M
def cores(n):                                  # y=[] on p, a={} the only leaf on w; v,p,w different; deg v>=3, p with another branch
    S=set()
    for L in seqs(n):
        P=parents(L); d=[0]*n
        for i in range(1,n): d[P[i]]+=1
        if d[0]<3: continue
        lf=[i for i in range(1,n) if d[i]==0 and P[i]]; nl=[0]*n
        for i in lf: nl[P[i]]+=1
        for y in lf:
            if d[P[y]]<2: continue
            for a in lf:
                if P[a]!=P[y] and nl[P[a]]==1: S.add(code(P,{y:'[]',a:'{}'}))
    return S
def graceful(E): return sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
def alone(E,y):                                # y leaf, comes off alone: from the definition
    if sum(y in e for e in E)!=1: return False
    z=lambda x:x-(x>y); return graceful([(z(a),z(b)) for a,b in E if y not in (a,b)])
