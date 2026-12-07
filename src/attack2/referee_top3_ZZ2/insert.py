from common import *
from splits import *
import glob, re, random, sys, collections
random.seed(7)
def cp_random(m, limit=5, tries=200):
    n=2*m+1; found=set()
    import itertools
    sys.setrecursionlimit(10000)
    for _ in range(tries):
        if len(found)>=limit: break
        cnt=[0]
        def rec(i,used,sums,perm):
            cnt[0]+=1
            if cnt[0]>200000: return None
            if i>n: return tuple(perm)
            cand=[s for s in range(1,n+1) if s not in used and m+2<=i+s<=3*m+2 and (i+s) not in sums]
            random.shuffle(cand)
            for s in cand:
                used.add(s); sums.add(i+s); perm.append(s)
                r=rec(i+1,used,sums,perm)
                if r: return r
                perm.pop(); used.discard(s); sums.discard(i+s)
            return None
        r=rec(1,set(),set(),[])
        if r: found.add(r)
    return list(found)
cpcache={}
def inserted_blocks(T):
    out=[('F2',[ (a+T-0,b+T-0,c+T-0) for (a,b,c) in []])]
    out=[]
    # F2 at offset T: F2(m) uses labels m+1..; generated with m=T directly
    out.append(('F2',F2(T)))
    if T not in cpcache: cpcache[T]=cp_random(T) if T<=12 else []
    S=cpcache[T]
    for _ in range(2):
        if S: out.append(('F1',block_from(T,random.choice(S),random.choice(S))))
    return out
def insert(bl,T,ins,m):
    j=len(ins); sh=lambda v: v if v<=T else v+3*j
    new=[tuple(sh(v) for v in leg) for leg in bl]+list(ins)
    return new
if __name__=='__main__':
    srcs=[]  # (m,k,block,T)
    for fn in glob.glob('/tmp/claude-0/zz/s_*.txt'):
        mm=re.match(r'.*s_(\d+)_(\d+)_(\d+)\.txt',fn); m,k,T=map(int,mm.groups())
        for b in read_blocks(fn): srcs.append((m,k,b,T))
    for fn in glob.glob('/tmp/claude-0/zz/b_*.txt'):
        mm=re.match(r'.*b_(\d+)_(\d+)\.txt',fn); m,k=map(int,mm.groups())
        bl=read_blocks(fn)
        random.shuffle(bl)
        for b in bl[:300]:
            for T in splits(b,m): srcs.append((m,k,b,T))
    print('source (block,T) candidates:',len(srcs))
    # confirm each candidate is a split under definition (both conventions) and bound
    for (m,k,b,T) in srcs:
        assert valid(b,m) and is_split(b,T) and is_split(b,T,True) and 2*k<=3*(T-m),(m,k,b,T)
    random.shuffle(srcs)
    nontriv=[s for s in srcs if s[3]<s[0]+3*s[1]]; triv=[s for s in srcs if s[3]==s[0]+3*s[1]]
    print('nontrivial-T candidates',len(nontriv),'top-T',len(triv))
    pairs=0; bad=0; byk=collections.Counter(); nontrivpairs=0
    for (m,k,b,T) in nontriv+triv[:300]:
        for name,ins in inserted_blocks(T):
            assert valid(ins,T)
            new=insert(b,T,ins,m)
            pairs+=1
            if T<m+3*k: nontrivpairs+=1
            if not valid(new,m) or len(new)!=k+len(ins): bad+=1; print('INSERT FAIL',m,k,b,T,name)
            byk[(m,k,T<m+3*k)]+=1
    print('hole insertions checked',pairs,'(nontrivial split T:',nontrivpairs,') failures',bad)
    print(sorted(byk.items()))
