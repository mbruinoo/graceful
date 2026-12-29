import random,itertools
# caterpillar: spine list of leaf counts; root = one spine end (level 1)
def cat(sp):
    adj=[];lev=[];par=[]
    prev=-1
    kids=[]
    order=[]
    n=0
    nodes=[]
    for i,l in enumerate(sp):
        s=n;n+=1;nodes.append((s,prev,i+1))
        for _ in range(l): nodes.append((n,s,i+2));n+=1
        prev=s
    return nodes
def levels(nodes,spinefirst):
    # nodes in level order; within a level spine node before or after leaves
    sp={p for _,p,_ in nodes}
    return sorted(nodes,key=lambda t:(t[2],(t[0] in sp)!=spinefirst))
def assign(nodes,order,odd,even,skip=()):
    lab={}
    for v,p,l in order:
        if v in skip: continue
        lab[v]=next(odd if l%2 else even)
    return lab
def cnt(st,d):
    while True: yield st; st+=d
def test(a,b,c,verb=False):
    A,B,C=cat(a),cat(b),cat(c);m1,m2,m3=len(A),len(B),len(C)
    r1,r3=[sum(1 for x in X if x[2]%2==0) for X in (A,C)]
    res=[]
    for o in itertools.product((0,1),repeat=3):
      for rev in itertools.product((0,1),repeat=1):
        M=m1+m2+m3
        O=levels(A,o[0])[::-1]; la=assign(A,O,cnt(M,-1),cnt(0,1))
        O=levels(C,o[1]); lc=assign(C,O,cnt(m2+m3+r1-1,-1),cnt(r1+1,1))
        O=levels(B,o[2]); O=O[::-1] if rev[0] else O
        lb=assign(B,O,cnt(r1+r3+1,1),cnt(m2+r1+r3-1,-1),skip=(0,)); lb[0]=m2+m3+r1
        labs=[*la.values(),*lb.values(),*lc.values(),r1]
        d=[abs(L[v]-L[p]) for X,L in((A,la),(B,lb),(C,lc)) for v,p,_ in X if p>=0]+[abs(r1-L[0]) for L in(la,lb,lc)]
        if sorted(labs)==list(range(M+1)) and sorted(d)==list(range(1,M+1)): return True
    return False
random.seed(1)
ok=bad=0;ex=[]
for _ in range(3000):
    t=[[random.randint(0,3) for _ in range(random.randint(1,5))] for _ in range(3)]
    # any order of the three arms allowed
    if any(test(*p) for p in itertools.permutations(t)): ok+=1
    else:
        bad+=1; ex.append((sum(len(x)+sum(x) for x in t),t))
print("printed rule, some order/orientation works:",ok,"fails:",bad); print(sorted(ex)[:4])
