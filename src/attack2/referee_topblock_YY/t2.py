import sys, itertools, random
from tb import *
fam = {'B1':B1,'B2':B2,'B3':B3,'B4':B4,'B5':B5}
def fam_blocks(m):
    for n,f in fam.items():
        if n=='B3' and m%2==0: continue
        yield n, f(m)
# splits of families for all m<=40
exp = {}
for m in range(1,41):
    for n,b in fam_blocks(m):
        s = splits(m,b); top=m+2*len(b)
        exp.setdefault(n,set()).add(tuple(t for t in s if t!=top)==({'B2':(2*m+1,),'B5':(3*m+1,)}.get(n,())))
print('non-top splits match claims (B2:2m+1, B5:3m+1, others none):',exp)
# enumerated pool
pool = {}
for line in open('/tmp/claude-0/pool.txt'):
    p=line.split(); m,k=int(p[0]),int(p[1])
    legs=[tuple(map(int,t.split(':'))) for t in p[2:]]
    assert check(m,legs)
    pool.setdefault(m,[]).append(legs)
print('pool sizes',{m:len(v) for m,v in pool.items()})
def blocks_at(m):
    """small blocks at offset m: families plus enumerated"""
    out=[b for n,b in fam_blocks(m)]
    out+=pool.get(m,[])
    return out
# C1
n_c1=n_ok=0; bad=[]
random.seed(1)
for m in range(1,4):
    for S in pool[m]+[b for n,b in fam_blocks(m)]:
        for T in splits(m,S):
            for H in blocks_at(T) if T<=3 else [b for n,b in fam_blocks(T)]:
                if len(H)>40: continue
                R=insert_hole(m,S,T,H); n_c1+=1
                if check(m,R) and is_split(m,R,T+2*len(H)): n_ok+=1
                else: bad.append((m,len(S),T,len(H)))
print('C1 tests',n_c1,'ok',n_ok,'bad',bad[:5])
# C1 also families up to m=20 with all splits, H = families at offset T (T up to 20 only)
n=0;bad=[]
for m in range(1,21):
    for nm,S in fam_blocks(m):
        for T in splits(m,S):
            for nh,H in fam_blocks(T):
                if len(H)>200: continue
                R=insert_hole(m,S,T,H); n+=1
                if not(check(m,R) and is_split(m,R,T+2*len(H))): bad.append((nm,m,T,nh))
print('C1 family x family',n,'bad',bad[:5])
# iterated C1: split of result reused
n=0;bad=[]
for m in range(1,9):
    for nm,S in fam_blocks(m):
        cur=S;curm=m
        for it in range(3):
            T=max(splits(m,cur))
            # pick a family block at offset T; use T (top split => stacking)
            nh,H=random.choice(list(fam_blocks(T)))
            cur=insert_hole(m,cur,T,H); n+=1
            if not check(m,cur): bad.append((nm,m,it))
print('C1 iterated',n,'bad',bad)
# Ladder wrapper: (m,k) from (2m+1, k-2m-2), k>=6m+5
n=0;bad=[]
for m in range(1,16):
    L=B2(m); assert 2*m+1 in splits(m,L)
    for nh,H in fam_blocks(2*m+1):
        j=len(H)
        if j<4*m+3: bad.append(('H too small?',m,nh,j)); continue
        R=insert_hole(m,L,2*m+1,H); n+=1
        if not (check(m,R) and len(R)==2*m+2+j): bad.append((m,nh))
print('ladder wrapper',n,'bad',bad)
# C2 cap
n=0;bad=[]
for m in range(1,3+1):
    for S in pool[m]+[b for nn,b in fam_blocks(m)]:
        for T in splits(m,S):
            R=cap(m,S,T); n+=1
            ok=check(m,R) and len(R)==len(S)+2*T+2 and is_split(m,R,2*T+1)
            if not ok: bad.append((m,len(S),T))
for m in range(1,16):
    for nm,S in fam_blocks(m):
        for T in splits(m,S):
            R=cap(m,S,T); n+=1
            ok=check(m,R) and len(R)==len(S)+2*T+2 and is_split(m,R,2*T+1)
            if not ok: bad.append((nm,m,T))
print('C2 cap',n,'bad',bad[:8])
# C2 with T not a split (should fail typically)
nf=0;nt=0
for m in range(1,3):
    for S in pool[m]:
        top=m+2*len(S)
        for T in range(m,top+1):
            if is_split(m,S,T): continue
            nt+=1
            if check(m,cap(m,S,T)): nf+=1
print('C2 at non-splits: tested',nt,'still valid',nf)
nf=0;nt=0
for m in range(1,3):
    for S in pool[m]:
        top=m+2*len(S)
        for T in range(m,top+1):
            if is_split(m,S,T): continue
            for H in blocks_at(T) if T<=3 else []:
                nt+=1
                if check(m,insert_hole(m,S,T,H)): nf+=1
print('C1 at non-splits: tested',nt,'still valid',nf)
