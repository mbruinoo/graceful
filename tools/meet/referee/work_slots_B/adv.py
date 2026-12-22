"""Adversarial larger branches (at most 3 edges at a node): twins (root with two equal branches), and branches with every
odd-depth node of degree 3. Every slot balance allows is asked of the CP-SAT solver.  usage: adv.py kind n seed seconds"""
import sys,random,time
from solve import parse,solve
kind,n,seed,T=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); R=random.Random(seed)
def rnd(k):
    if k==1: return "()"
    if k==2 or R.random()<.25: return "("+rnd(k-1)+")"
    a=R.randint(1,(k-1)//2)
    if (k-1)%2==0 and R.random()<.5: x=rnd((k-1)//2); return "("+x+x+")"
    return "("+"".join(sorted([rnd(a),rnd(k-1-a)],reverse=True))+")"
def fam(k):       # k=1 mod 3: root at even depth; k=0 mod 3: degree-3 node
    if k==1: return "()"
    if k%3==0:
        a=R.randrange(1,k-1,3); return "("+"".join(sorted([fam(a),fam(k-1-a)],reverse=True))+")"
    if k==4 or R.random()<.4: return "("+fam(k-1)+")"
    a=R.randrange(3,k-3,3) if k>7 else 3
    return "("+"".join(sorted([fam(a),fam(k-1-a)],reverse=True))+")"
def balance(P):
    n=len(P);dep=[0]*n;kid=[0]*n
    for v in range(1,n): dep[v]=dep[P[v]]+1; kid[P[v]]+=1
    A=[v for v in range(n) if dep[v]%2==0];B=[v for v in range(n) if dep[v]%2]
    def sums(f,fac,skip):
        O=9999;d={(0,0):1<<O};a,b=fac.count(1),fac.count(2)
        for p in range(f):
            if p==skip: continue
            w=2*p-f+1;e=dict(d)
            for (i,j),x in d.items():
                for k,s in (((i+1,j),w),((i,j+1),2*w)):
                    if k[0]<=a and k[1]<=b: e[k]=e.get(k,0)|(x<<s if s>=0 else x>>-s)
            d=e
        x=d.get((a,b),0);return {i-O for i in range(x.bit_length()) if x>>i&1}
    f=len(A);sb=sums(len(B),[kid[v] for v in B],-1);fa=[kid[v] for v in A if v]
    return [t for t in range(f) if any(-(s+(kid[0]-1)*(2*t-f+1)) in sb for s in sums(f,fa,t))],f
t0=time.time();seen=set();yes=no=unk=0
while time.time()-t0<T:
    s=(lambda x:"("+x+x+")")(rnd((n-1)//2)) if kind=="twin" else fam(n)
    if s in seen: 
        if len(seen)>=60 and R.random()<.01: break
        continue
    seen.add(s);P=parse(s);bal,f=balance(P)
    for t in bal:
        if t>f-1-t: continue            # inside out
        r,_=solve(P,t,15,1)
        yes+=r=="yes"
        if r!="yes": no+=r=="no";unk+=r=="unknown";print(kind,n,s,"slot",t,"of",f,r,flush=True)
print(kind,n,"branches",len(seen),"slots found",yes,"impossible",no,"undecided",unk)
