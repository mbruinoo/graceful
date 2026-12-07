import sys,itertools,random; sys.dont_write_bytecode=True
from ref import check,L6,L8
def L4(m):
    r=[(5*m+9+2*i,m+2+i,4*m+7-i) for i in range(1,m+1)]
    r+=[(5*m+8+2*i,2*m+4+i,5*m+8-i) for i in range(1,m+1)]
    r+=[(7*m+11,4*m+7,3*m+6),(5*m+9,m+2,5*m+8),(7*m+10,3*m+5,2*m+3),(7*m+12,2*m+4,m+1)]
    return r
def delta(x,h): return -x-h if x<=0 else h+1-x
def fatten(legs,h):
    w=2*h+1; out=[]
    for (a,b,c) in legs:
        for i in range(-h,h+1):
            d1=delta(i,h); d2=delta(d1,h)
            out.append((w*a+i,w*b+d1,w*c+d2))
    return out
# all blocks at small (mu,G) by brute force
def blocks(mu,G):
    labs=list(range(mu+1,mu+3*G+1)); res=[]
    # DFS: choose legs; lengths must tile
    def rec(rem_l,rem_len,cur):
        if not rem_l:
            res.append(list(cur));return
        a=max(rem_l)  # leg containing largest label? not necessarily; just pick the leg containing the smallest unused label
    # simple: pick leg containing min remaining label
    def rec2(rem_l,rem_len,cur):
        if not rem_l: res.append(list(cur));return
        s=min(rem_l)
        for pos in range(3):
            others=[x for x in rem_l if x!=s]
            for p in itertools.permutations(others,2):
                t=list(p);t.insert(pos,s);a,b,c=t
                l=(a,abs(a-b),abs(b-c))
                if not(l[0]>l[1]>l[2]):continue
                if not all(x in rem_len for x in l) or len(set(l))<3:continue
                cur.append(tuple(t))
                rec2(rem_l-set(t),rem_len-set(l),cur)
                cur.pop()
    rec2(set(labs),set(labs),[])
    return res
tot=0;bad=0;rng=random.Random(1)
for mu in range(0,4):
    for G in range(1,5):
        bl=blocks(mu,G)
        for b in bl: assert check(b,mu) is None
        sel=bl if len(bl)<=60 else rng.sample(bl,60)
        for b in sel:
            for h in range(0,9):
                w=2*h+1;f=fatten(b,h);tot+=1
                if len(f)!=w*G or check(f,w*mu+h): bad+=1;print("FAIL",mu,G,h,b)
        print("mu",mu,"G",G,"blocks found",len(bl),flush=True)
for name,fam,mus in (("L4",L4,range(0,9)),("L6",L6,range(0,9)),("L8",L8,range(0,9))):
    for mu in mus:
        b=fam(mu); assert check(b,mu) is None
        for h in range(0,13):
            w=2*h+1;f=fatten(b,h);tot+=1
            if check(f,w*mu+h): bad+=1;print("FAIL",name,mu,h)
# offset-0 bases and k=(2m+1)G
sys.path.insert(0,'../top3b')
from fatten import BASE0
for G,b in BASE0.items():
    assert check(b,0) is None
    for h in range(0,60):
        f=fatten(b,h);tot+=1
        if check(f,h) or len(f)!=(2*h+1)*G: bad+=1;print("FAIL base",G,h)
print("tested",tot,"fattened blocks, failures",bad)
# sanity: lemma should fail if base isn't a block (negative control) and if offset claimed is wrong
b=L4(2); f=fatten(b,2); print("wrong-offset control:",check(f,5*2+2+1))
