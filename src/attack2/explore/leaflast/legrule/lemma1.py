# Check Lemma 1 (one-block insert) against brute force.
# Lemma 1: a leg of L vertices can be inserted at the centre with all L new labels in ONE old gap j
# iff the old edges that do not cross gap j have lengths exactly {L,2L,...,qL} (q>=0), (q+1)L lies in [j+1, j+L],
# and P_L has a graceful labelling with an end at relative label (q+1)L-j-1.  (Last condition: always true for L<=12, pathends.py.)
import random,itertools,sys
from ins import zig,check
from zz2 import edges
def brute(f,L,j):
    m=sum(map(len,f)); P=lambda v: v+(L if v>j else 0)
    E=[(P(u),P(v)) for u,v in edges(f)]; ol={abs(a-b) for a,b in E}
    if len(ol)<m: return False
    block=list(range(j+1,j+L+1)); need=set(range(1,m+L+1))-ol
    for y0 in block:
        if y0 not in need: continue
        def rec(path,left,need):
            if not left: return True
            for v in left:
                d=abs(v-path[-1])
                if d in need and rec(path+[v],left-{v},need-{d}): return True
            return False
        if rec([y0],set(block)-{y0},need-{y0}): return True
    return False
def lemma(f,L,j):
    Y=sorted(abs(u-v) for u,v in edges(f) if not (min(u,v)<=j<max(u,v)))
    q=len(Y)
    return Y==[L*i for i in range(1,q+1)] and j+1<=(q+1)*L<=j+L
# random graceful spider placements: all labellings of small spiders by brute force via random search
def randgraceful(legs,rng,tries=20000):
    m=sum(legs)
    for _ in range(tries):
        lab=list(range(1,m+1)); rng.shuffle(lab); f=[]; i=0
        for l in legs: f.append(lab[i:i+l]); i+=l
        ds=sorted(abs(u-v) for u,v in edges(f))
        if ds==list(range(1,m+1)): return f
    return None
rng=random.Random(5); agree=dis=pos=0
for t in range(300):
    k=rng.randint(1,4); legs=[rng.randint(1,4) for _ in range(k)]
    f=randgraceful(legs,rng)
    if f is None: continue
    m=sum(legs)
    for L in range(1,8):
        for j in range(m+1):
            b,l=brute(f,L,j),lemma(f,L,j)
            if b==l: agree+=1; pos+=b
            else: dis+=1; print('DISAGREE',f,L,j,b,l)
print('cases agree',agree,'(of which insertable',pos,') disagree',dis)
