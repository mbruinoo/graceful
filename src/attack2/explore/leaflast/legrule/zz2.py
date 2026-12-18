# Two-block zigzag insert (rule Z2): new labels form blocks A (lower) and B (upper) in the new numbering,
# the new leg alternates between A and B, moving monotonically inside each block.  Exhaustive over gap pairs
# and the 8 variants (start block, direction inside A, direction inside B).  Pure Python, no solver.
import sys,random
from ins import zig,check,randlegs
def edges(f):
    for l in f:
        prev=0
        for v in l: yield prev,v; prev=v
def inserts(f,L,variants=None,onlyfirst=False):
    m=sum(len(l) for l in f); M=m+L; E=list(edges(f)); out=[]
    for start in ('B','A'):
        nS=(L+1)//2; nO=L//2
        sA,sB=(nO,nS) if start=='B' else (nS,nO)
        for jA in range(m+1):
            for jB in range(jA,m+1):
                if sA==0 and jA!=jB: continue
                pass
                # position map
                def P(v): return v+(sA if v>jA else 0)+(sB if v>jB else 0)
                ol=[abs(P(u)-P(v)) for u,v in E]
                if len(set(ol))<m: continue
                a=P(jA)+1; b=(a+sA) if jA==jB else P(jB)+1
                A=list(range(a,a+sA)); B=list(range(b,b+sB))
                for dA in (1,-1):
                    for dB in (1,-1):
                        if variants and (start,dA,dB) not in variants: continue
                        AA=A[::dA]; BB=B[::dB]; S,O=(BB,AA) if start=='B' else (AA,BB)
                        y=[]
                        for i in range(L): y.append(S[i//2] if i%2==0 else O[i//2])
                        ds=[y[0]]+[abs(p-q) for p,q in zip(y,y[1:])]
                        if len(set(ds+ol))==M:
                            out.append((start,dA,dB,jA,jB,y))
                            if onlyfirst: return out,P
    return out,None
def apply(f,L,ins):
    start,dA,dB,jA,jB,y=ins; m=sum(len(l) for l in f)
    nS=(L+1)//2; nO=L//2; sA,sB=(nO,nS) if start=='B' else (nS,nO)
    P=lambda v: v+(sA if v>jA else 0)+(sB if v>jB else 0)
    g=[[P(v) for v in l] for l in f]+[y]; check(g); return g
def build(legs,variants=None,pick='first',rng=None,dfs=False,budget=[0]):
    legs=sorted(legs); f=zig(legs[0])
    def rec(f,i):
        if i==len(legs): return f
        budget[0]-=1
        if budget[0]<0: return None
        ins,_=inserts(f,legs[i],variants,onlyfirst=not dfs)
        if not ins: return None
        if pick=='rand': rng.shuffle(ins)
        for x in (ins if dfs else ins[:1]):
            r=rec(apply(f,legs[i],x),i+1)
            if r: return r
        return None
    return rec(f,1)
