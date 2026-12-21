# split_lib.py: bracket strings: parse, canonical forms, unrooted canonical form
def parse(t):
    P=[];st=[]
    for c in t:
        if c=='(':P.append(st[-1] if st else -1);st.append(len(P)-1)
        else:st.pop()
    C=[[] for _ in P]
    for i,p in enumerate(P):
        if p>=0:C[p].append(i)
    return P,C
def adj(P):
    A=[[] for _ in P]
    for i,p in enumerate(P):
        if p>=0:A[p].append(i);A[i].append(p)
    return A
def enc(A,x,p=-1): return '('+''.join(sorted((enc(A,y,x) for y in A[x] if y!=p),reverse=True))+')'
def cents(A):
    n=len(A);d=[len(a) for a in A];L=[x for x in range(n) if d[x]<=1];r=n
    while r>2:
        r-=len(L);N=[]
        for x in L:
            for y in A[x]:
                d[y]-=1
                if d[y]==1:N.append(y)
        L=N
    return L
def free(A): return min(enc(A,c) for c in cents(A))
