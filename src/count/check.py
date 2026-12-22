# checks of the three argued statements.  python3 check.py
import random, itertools; from mono import parse,enc,nodes
def gaps(B): # B: dict length -> left end. sorted inner gaps: g -> slots reached (gap g lies between slots g-1 and g)
    N=len(B); out={}
    for g in range(1,N+1):
        o=[l for l,a in B.items() if a<g<=a+l]; k=len(o)
        if k and min(o)==N-k+1: out[g]=[x for x in (g-(N-k+1),g+N-k) if 0<=x<=N]
    return out
def insert(B,g,p): # leaf into gap g at p; returns new line, slot of the leaf, new slot of p
    s=lambda x:x+(x>=g); R={}
    for l,a in B.items(): b=a+l; R[s(b)-s(a)]=s(a)
    q=s(p); assert abs(q-g) not in R; R[abs(q-g)]=min(q,g); assert sorted(R)==list(range(1,len(B)+2)); return R,g,q
R=random.Random(1); a=b=0
for _ in range(60):
    B={1:0}
    while len(B)<120:
        G=gaps(B); N=len(B)
        V=dict(B); V[N+1]=0; H=gaps(V); H.pop(N+1,None); assert all(H.get(g)==[x for x in t] or set(t)<=set(H.get(g,[])) for g,t in G.items()); a+=len(G)      # leaf on v
        ch=[(g,p) for g,t in G.items() for p in t if p]
        for g,p in R.sample(ch,min(3,len(ch))):
            C,y,q=insert(B,g,p); assert q in gaps(C)[y+1 if q<y else y]; b+=1                                                                         # leaf on p
        if not ch or R.random()<.3: B=V
        else: B=insert(B,*R.choice(ch))[0]
print('Lemma 1: leaf on v kept',a,'sorted gaps, leaf on p kept',b,'inserts, lines to 121 nodes, 0 failures')
ok=0
for n in range(4,16):
    for l in open('out/r%d'%n):
        t=l.split()
        if t[6]=='('+'()'*(n-3)+'([]))': assert int(t[4])==(n-1)//2 and int(t[12])==int(t[13])==1; ok+=1
print('one ready line: checked at',ok,'sizes')
def selfm(core,M): # placements of the core nodes on 1..M with {lengths of edges not at v} = {slots of nodes not next to v}; by greatest slot; up to symmetry
    x=parse(core); L=[]; 
    def g(q,i,d):
        for c in q[1]: L.append((i,d)); g(c,len(L),d+1)
    g(x,0,0); from collections import Counter; S={}
    for f in itertools.permutations(range(1,M+1),len(L)):
        s=(0,)+f
        A={s[j+1] for j,(i,d) in enumerate(L) if d>0}; D={abs(s[j+1]-s[i]) for j,(i,d) in enumerate(L) if d>0}
        if A==D and len(D)==sum(d>0 for _,d in L): S.setdefault(max(f),set()).add(frozenset((s[i],s[j+1]) for j,(i,d) in enumerate(L)))
    return {m:len(S[m]) for m in S}
LT={}
for n in range(3,16):
    for l in open('out/r%d'%n): t=l.split(); LT[t[0]]=int(t[4])
bad=c=0
for core in ('((()))','((()()))','(((())))','((())(()))','((()()()))','((())(()()))'):
    k=len(core)//2-1; S=selfm(core,13 if k<5 else 11); 
    for m in range(0,16-k-1):
        N=k+m
        if N>max(S,default=0) and N>(13 if k<5 else 11): continue
        x=parse(core); x[1]+=[[False,[]]]*m; pred=sum(v for M,v in S.items() if M<=N); got=LT.get(enc(x),0); c+=1; bad+=pred!=got
        if pred!=got: print(core,m,pred,got)
print('Lemma 3: core + m leaves on v:',c,'cases,',bad,'wrong')
