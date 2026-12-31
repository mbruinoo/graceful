from ref import *
import ref
rng=random.Random(3)
print("== controls on K")
E,adj=tree('ary',60000,4,rng); n=60000; s=20
B=K_build(E,adj,4,s,rng); M=len(B['units']); order=list(range(M)); rng.shuffle(order)
def tryit(name,B2,o):
    try: K_check(E,B2,n,4,s,o,1500); print(name,'accepted')
    except AssertionError as e: print(name,'rejected')
tryit('honest',B,order)
# unbalanced: take a chunk's two classes the same way round (larger+larger low)
B2=dict(B); B2['cls']=dict(B['cls'])
for A,A2 in B['units'][:50]:
    a,b=B2['cls'][A2]; B2['cls'][A2]=(b,a)
tryit('no balancing (larger classes both low)',B2,order)
B3=dict(B); B3['cls']={k:(v[0][:],v[1][:]) for k,v in B['cls'].items()}
A,_=B3['units'][0]; a,b=B3['cls'][A]; a[0],b[0]=b[0],a[0]
tryit('two-colouring broken in one chunk',B3,order)
# adversarial order (greedy neighbour chaining): does the random-order bound catch it?
conn,_=K_check(E,B,n,4,s,order,1500)
nb=defaultdict(list)
for o,u,v in conn: nb[u].append(v); nb[v].append(u)
seen=set(); adv=[]
for r in range(M):
    if r in seen: continue
    qu=[r]; seen.add(r)
    for u in qu:
        adv.append(u)
        for v in nb[u]:
            if v not in seen: seen.add(v); qu.append(v)
o,iv,out,w=levels(M,conn,random.Random(5),8)
for C in (400,4000):
    mr,bd=final_bound(conn,o,n,s,M,B['q'],out[-1][1],w,C); ma,_=final_bound(conn,adv,n,s,M,B['q'],out[-1][1],w,C)
    print('C',C,'bound from dealt levels %.0f, dealt order %d, breadth-first order %d'%(bd,mr,ma))
print("== concentration: change of sum p_e under one swap, vs 8 s D lambda/G'")
G=M; G2=math.ceil(G**.75); lam=G2**2/G**1.125
def Z(assign,k,base,ex):
    iv=[None]*M; pos=0
    for i in range(k):
        l=base+(i<ex)
        for x in assign[pos:pos+l]: iv[x]=(pos,l)
        pos+=l
    return iv
def mass(iv,o,lo,hi):
    f=density(conn,iv,M,o); return sum((f[y]+f[y+1])/2 for y in range(int(lo),int(hi)))
k=M//G2; base,ex=divmod(M,k); u=list(range(M)); rng.shuffle(u)
worst=0
for t in range(60):
    y=rng.randrange(0,M-int(lam)-1); i,j=rng.sample(range(M),2); v=u[:]; v[i],v[j]=v[j],v[i]
    for o in (True,False):
        worst=max(worst,abs(mass(Z(u,k,base,ex),o,y,y+int(lam))-mass(Z(v,k,base,ex),o,y,y+int(lam))))
print('lambda %.1f worst change %.4f allowed %.4f'%(lam,worst,8*s*4*lam/G2))
print("== W: greedy layout, windows, S(m) size, inside bounds (asserted)")
for kind,n,D,s,C in [('random',100000,4,50,2000),('ary',100000,4,100,5000),('random',200000,4,100,5000),('path',20000,2,40,2000),('comb',99999,4,50,2000),('ary',5000,4,7,60),('random',200000,6,10,200)]:
    E,adj=tree(kind,n,D,rng)
    print(kind,n,D,'s',s,'C',C,'blocks/C %.3f..%.3f conn/C %.3f |S| %d <= %.0f'%W_check(E,adj,D,s,C,rng))
