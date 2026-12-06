from kk_gadget import *
import itertools
# Lemma 3 identity: Q(a,b) = F(floor(b/2),ceil(a/2)) + F(floor(a/2),ceil(b/2)) for a≡b mod 2, a,b up to 200
bad=0;cnt=0
for a in range(1,201):
    for b in range(1,201):
        if (a-b)%2: continue
        lhs=Q([a,b]); f1=Fms(b//2,(a+1)//2); f2=Fms(a//2,(b+1)//2)
        cnt+=1
        if lhs!=f1+f2 or sum(f1.values())!=sum(f2.values()): bad+=1; print("L3 fail",a,b)
print("Lemma 3 identity pairs checked",cnt,"fails",bad)
# also P_n = R_{2ceil(n/2)} + 2P_{floor(n/2)}
print("P_n split ok:",all(P(n)==R(2*((n+1)//2))+scale(P(n//2),2) for n in range(1,300)))

# gadgets from F-split with proved F: build perm and verify 2Q(a,b)
built=0;fails=0;skipped=0
for a in range(1,121):
    for b in range(a,121):
        if (a-b)%2: continue
        r1,n1=build_F(b//2,(a+1)//2); r2,n2=build_F(a//2,(b+1)//2)
        if r1 is None or r2 is None: skipped+=1; continue
        g=interleave(r1,r2)
        built+=1
        if jumps(g)!=scale(Q([a,b]),2): fails+=1; print("gadget fail",a,b)
print("same-parity gadgets {a,b} a<=b<=120 built from proved F cases:",built,"fails",fails,"not covered",skipped)
# {1,b}, b odd up to 399
ok=0
for b in range(1,400,2):
    r1,_=build_F(b//2,1); r2,_=build_F(0,(b+1)//2)
    g=interleave(r1,r2); ok+= jumps(g)==scale(Q([1,b]),2)
print("{1,b} b odd <=399:",ok,"of",len(range(1,400,2)))

# halving corollary
# 2*P_{2c} = 2R_{2c} + 4P_c; here O entries 2c; 4Q(O') = 2*(2Q(O')).  base: from thm1 for consecutive
def base(a,j):
    if j==0: return thm1_perm(a)
    return None
def gadget_pair(a,j):
    # halving: Q(O)=sum_c R_{2c} (+) 2Q(O/2); sizes equal -> interleave(concat reversals, gadget(O/2))
    if j==0: return thm1_perm(a)
    cs=[2**(j-1)*a,2**(j-1)*(a+1)]
    X=concat(*[reversal(2*c) for c in cs])
    return interleave(X, gadget_pair(a,j-1))
okc=0;tot=0
for j in range(0,5):
    for a in range(1,(25 if j<4 else 6)):
        tot+=1
        O=[2**j*a,2**j*(a+1)]
        okc+= jumps(gadget_pair(a,j))==scale(Q(O),2)
print("halving {2^j a,2^j(a+1)}, j<=4:",okc,"of",tot)

# Lemma 4: exhaustive small search for designs, build rho, check jumps
def designs(p,q):
    n=p+q
    out=[]
    for S in itertools.combinations(range(1,n+1),q):
        Sset=set(S); nonS=[c for c in range(1,n+1) if c not in Sset]
        for sig in itertools.permutations(range(1,n+1)):
            if sorted(abs(sig[c-1]-c) for c in nonS)!=list(range(1,p+1)): continue
            if sorted(abs(2*(sig[c-1]+c)-(2*n+3)) for c in S)!=list(range(1,2*q,2)): continue
            out.append((Sset,sig))
    return out
def build_design(p,q,Sset,sig):
    n=p+q; rho=[0]*(2*n+1)
    for c in range(1,n+1):
        x=2*c-1
        rho[x]= 2*sig[c-1]-1 if c not in Sset else 2*(n+1-sig[c-1])
    for x in range(1,2*n,2):
        rho[2*n+1-x]=2*n+1-rho[x]
    return rho[1:]
tot=0;good=0;nd=Counter()
for n in range(1,8):
    for q in range(1,n+1):
        p=n-q
        ds=designs(p,q); nd[(p,q)]=len(ds)
        for S,sig in ds:
            tot+=1
            try: good+= jumps(build_design(p,q,S,sig))==Fms(p,q)
            except AssertionError: pass
print("Lemma 4 designs found for p+q<=7:",tot,"valid F-perms",good)
print("(p,q) with no design, p+q<=7:",[k for k,v in nd.items() if v==0])
