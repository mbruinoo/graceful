# big.py SEED : random tests at 30 to 200 nodes (and more) of items 1, 3, 4 of the referee report, from the definitions only.
import sys,random
from collections import Counter
R=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def lens(pos,E): return sorted(abs(pos[a]-pos[b]) for a,b in E)
def graceful(pos,E): n=len(E)+1; return len(pos)==n and sorted(pos.values())==list(range(n)) and lens(pos,E)==list(range(1,n))
def tree(E,n):
    A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    s={0}; st=[0]
    while st:
        for w in A[st.pop()]:
            if w not in s: s.add(w); st.append(w)
    return len(s)==n and len(E)==n-1
# --- item 1: the order, on random trees of several shapes, any choice the rule allows, all the way down
def order(n,w):
    P=[-1]+[0 if i<=w[1] else R.randrange(max(0,i-w[0]),i) for i in range(1,n)]; ch=Counter(P[1:]); alive=set(range(1,n)); tips=0; inn=0; d=ch[0]
    while True:
        off=[y for y in alive if ch[y]==0 and P[y]!=0]
        if not off: break
        a=[y for y in off if ch[P[y]]>1]; y=R.choice(a or off); p=P[y]; alive.discard(y); ch[p]-=1
        assert ch[0]==d
        if a: inn+=1; assert ch[p]>0
        else:
            tips+=1; lv=Counter(P[x] for x in alive if ch[x]==0 and P[x]!=0); assert max(lv.values(),default=0)<2
    assert all(P[x]==0 for x in alive) and len(alive)==d
    return tips,inn
t=i=0
for _ in range(400):
    a,b=order(R.randint(30,200),R.choice([(3,3),(8,3),(1000,3),(1000,0),(30,1),(5,2)])); t+=a; i+=b
print('item 1: 400 random trees, 30 to 200 nodes: tip steps',t,'inner steps',i,'violations 0')
# --- path lines with an end on any slot: the referee's own recursion (report, item 4)
def zig(m):                       # path on m nodes, first node on slot 0: slots in path order
    a,b,o=0,m-1,[]
    while a<=b:
        o.append(a); a+=1
        if a<=b: o.append(b); b-=1
    return o
def glue(H,qend,B,bend,far=True):          # H, B slot lists in path order, H with a throat; join end qend of H to end bend of B; B is mirrored if needed.  Checks the depth condition.
    h,M=len(H),len(B); a=throat(H); q=H[qend]; left=q<a; t=a-1-q if left else q-a
    b=B[bend]; behind=M-1-b if left else b
    if behind!=t: B=[M-1-x for x in B]; b=B[bend]; behind=M-1-b if left else b
    assert behind==t,(H,B)
    if 2*behind==M-1 and M>1:       # b in the exact middle: both ways round fit.  far: b beyond the throat of B, so a throat is left; else the free end of B faces q
        thr=throat(B); beyond=(b>=thr) if left else (b<thr)
        if beyond!=far: B=[M-1-x for x in B]; b=B[bend]
    H2=[x if x<a else x+M for x in H]; B2=[x+a for x in B]
    if qend==0: H2.reverse()
    if bend!=0: B2.reverse()
    return H2+B2                  # path order: free end of H ... q b ... free end of B
def throat(H):                    # number of slots left of a gap under every bracket
    if len(H)==1: return 1
    lo=max(min(x,y) for x,y in zip(H,H[1:])); hi=min(max(x,y) for x,y in zip(H,H[1:])); assert lo<hi and hi==lo+1; return hi
from functools import lru_cache
@lru_cache(None)
def A(h,j):                       # h even, 0<=j<h/2: line with a throat, first node on slot j
    assert h%2==0 and 0<=j<h//2
    if h>=4*j+4:                  # rule 1
        L=zig(2*j+2); r=glue(L,0,A(h-2*j-2,j),0)
    elif h==4*j+2: r=glue(zig(2*j+1),0,zig(2*j+1),-1)[::-1]   # rule 2: middle end of the zigzag at the join
    else: c=(h-2*j-2)//2; r=glue(A(2*j,j-1-c),0,zig(2*c+2),-1); r=r[::-1]     # rule 3
    if r[0]==h-1-j: r=[h-1-x for x in r]
    assert r[0]==j,(h,j,r); throat(r); return tuple(r)
@lru_cache(None)
def G(m,t):                       # any m, any slot t: graceful, first node on slot t
    if 2*t>m-1: return tuple(m-1-x for x in G(m,m-1-t))
    if t==0: return tuple(zig(m))
    if m<=4*t: c=(m-2*t-1)//2; r=glue(A(2*t,t-1-c),0,zig(m-2*t),-1,False)[::-1]
    else: r=glue(zig(2*t+1),0,G(m-2*t-1,t),0)
    if r[0]!=t: r=[m-1-x for x in r]
    assert r[0]==t,(m,t,r); return tuple(r)
if __name__=='__main__':
    sys.setrecursionlimit(10**5)
    okp=lambda r: sorted(r)==list(range(len(r))) and sorted(abs(x-y) for x,y in zip(r,r[1:]))==list(range(1,len(r)))
    c=0
    for m in range(1,161):
        for t in range(m): r=G(m,t); assert okp(r) and r[0]==t; c+=1
    for h in range(2,161,2):
        for j in range(h//2): assert okp(A(h,j))
    for _ in range(300): m=R.randint(161,1500); t=R.randrange(m); r=G(m,t); assert okp(r) and r[0]==t
    print('item 4, path ends: every m to 160 and every slot (',c,') and 300 random m to 1500: wrong 0')
    # --- items 3 and 4 on whole trees: grow by theorem 4 in the general form, then a bare leg last
    T=L=0; mx=0; neg=0; negok=0
    for _ in range(3000):
        N=R.randint(30,200); left=[0]; right=[]; E=[]; n=1
        while n<N:
            if R.random()<.25: right.append(n); E.append((0,n)); n+=1; continue
            q=R.choice(left+right) if R.random()<.5 else R.choice(left[-4:]+right[:4]); inl=q in left; d=len(left)-1-left.index(q) if inl else right.index(q)
            l=d+R.choice([0,0,0,1,3]); 
            if l>60: continue
            x,y=n,n+1; lv=list(range(n+2,n+2+l)); n+=2+l; E+=[(q,x),(x,y)]+[(y,z) for z in lv]; R.shuffle(lv)
            if inl: left.append(y); right=lv[:l-d]+[x]+lv[l-d:]+right
            else: right.insert(0,y); left=left+lv[:d]+[x]+lv[d:]
            T+=1
        s=left+right; pos={u:i for i,u in enumerate(s)}; a=len(left)
        assert tree(E,n) and graceful(pos,E) and pos[0]==0 and all(min(pos[u],pos[w])<a<=max(pos[u],pos[w]) for u,w in E); mx=max(mx,n)
        q=R.randrange(n); inl=pos[q]<a; d=a-1-pos[q] if inl else pos[q]-a; m=d+1+R.choice([0,0,1,2,7,30]); P=G(m,d)
        new=list(range(n,n+m)); blk=[None]*m
        for u,x in zip(new,P): blk[m-1-x if inl else x]=u
        E2=E+[(q,new[0])]+list(zip(new,new[1:])); s2=left+blk+right; p2={u:i for i,u in enumerate(s2)}
        assert tree(E2,n+m) and graceful(p2,E2) and p2[0]==0; L+=1; mx=max(mx,n+m)
    print('items 3, 4: 3000 trees,',T,'branches hung, a leg last on each, largest',mx,'nodes: wrong 0')
    # --- the shape rule: S rooted at v, parents first, every edge subdivided, l(w) >= number of nodes of S strictly between parent and w
    for _ in range(1000):
        k=R.randint(2,14); left=[0]; right=[]; E=[]; n=1; S=[0]; l0=R.randint(0,5); par=[None]
        for _ in range(l0): right.append(n); E.append((0,n)); n+=1
        for i in range(1,k):
            j=R.randrange(i); l=i-1-j+R.choice([0,0,2]); q=S[j]; x,y=n,n+1; lv=list(range(n+2,n+2+l)); n+=2+l; E+=[(q,x),(x,y)]+[(y,z) for z in lv]
            d=len(left)-1-left.index(q); assert d==i-1-j                   # depth read from the shape
            left.append(y); right=lv[:l-d]+[x]+lv[l-d:]+right; S.append(y)
        pos={u:i for i,u in enumerate(left+right)}; assert tree(E,n) and graceful(pos,E) and pos[0]==0
    print('shape rule: 1000 random S on 2 to 14 nodes: wrong 0')
