# Exact integer form of the three-leg lemma. Legs a<=b<=c (nodes without the centre). Blocks bottom to top:
#   A_c (nodes 1..p of leg c), A_b (1..q of leg b), E_c (p+1..c), E_b (q+1..b), W (all of leg a), centre.
# Cut edges at the boundaries in that order: A_c-E_c, A_b-E_b, centre-A_c, centre-A_b, centre-W.
# Returns the end places of every block, or None. Node j of a leg has colour j mod 2; the centre colour 0.
def plan(a,b,c,p,q):
    if not (1<=q<b and 1<=p<c): return None
    blocks=[(1,p),(1,q),(p+1,c-p),(q+1,b-q),(1,a),(0,1)]   # (first node, number of nodes)
    cnt=lambda st,n,col: (n+1)//2 if st%2==col else n//2
    N=[0]*6; N0=[0]*6; t=t0=0
    for i,(st,n) in enumerate(blocks):
        N[i]=t; N0[i]=t0; t+=n; t0+=cnt(st,n,0)
    M=[N[i+1] for i in range(5)]
    below=lambda i,col: N0[i] if col==0 else N[i]-N0[i]
    ends=[None]*5
    def piece(i,node,P):       # the node of this piece gets global place P; returns (other node, its global place)
        st,n=blocks[i]; col=node%2; x=P-below(i,col); half=(n-1)//2; y=half-x
        other=st+n-1 if node==st else st
        if not (0<=x<=half) or y<0 or y>=cnt(st,n,other%2): return None
        if n%4==1 and n>1 and x==n//4: return None          # the one place a path's end cannot take
        ends[i]=((node,x),(other,y))
        return other, y+below(i,other%2)
    Pu=below(5,0)
    for near,far,bu,bf,cut in ((0,2,2,0,p),(1,3,3,1,q)):
        r=piece(near,1,M[bu]-1-Pu)
        if not r: return None
        node,P=r                                            # node = cut
        if not piece(far,cut+1,M[bf]-1-P): return None
    if not piece(4,1,M[4]-1-Pu): return None
    return blocks,ends,N,N0,M
def find(a,b,c):
    q0=range(max(1,a+b-c-4),min(a+4,b))
    for q in q0:
        lo=max(2*q+c-a-b,b+c-a-q)-4; hi=min(a+b-q,b+c-a)+4
        for p in range(max(1,lo),min(c,hi+1)):
            if plan(a,b,c,p,q): return p,q
    return None
if __name__=="__main__":
    import sys, collections
    H=int(sys.argv[1]); bad=collections.Counter(); ex=collections.defaultdict(list); tot=0
    for a in range(1,H//2+1):
        for b in range(a,2*a+1):
            for c in range(b,2*a+1):
                tot+=1
                if not find(a,b,c):
                    key=(min(b-a,9),min(c-b,9),min(2*a-c,9)); bad[key]+=1; ex[key].append((a,b,c))
    print("triples",tot,"no plan",sum(bad.values()))
    for k,v in sorted(bad.items(), key=lambda z:-z[1])[:25]: print("(b-a,c-b,2a-c) capped at 9:",k,v,ex[k][:3],ex[k][-2:])
