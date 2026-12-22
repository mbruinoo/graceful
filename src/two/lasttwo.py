#!/usr/bin/env python3
"""lasttwo.py : the last two branches of v put in together, as the final step of the slot-set builder of src/e2e (that folder is imported, not edited).
X = v with the other branches, a line with a throat and v on slot 0, so t = far(X) - 1 slots lie behind v.  Into the throat go two shells:
  outer branch C (c nodes, near(C) on the root's side opposite ... see WRITEUP.md), a line of C with a throat; inner branch A (a nodes), any graceful line.
  keep : root of C on the far side, slot t from outside;           A has a - 1 - t - near(C) slots before its root     (arcs from v: M and a)
  swap : root of C on v's side, slot a - 1 - t from outside;        A has a - 1 - t + near(C) slots before its root     (arcs from v: a and M)
  two bare legs: the shells of twolegs.py (up to 4 shells, pieces of the legs).
Patches slots.Slots.finish; every line is checked from the definition before it is returned."""
import os,sys,itertools
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../e2e');sys.path.insert(0,D)
import slots
from e2e import check
from twolegs import legs
STATS={'keep':0,'swap':0,'legs':0}
def bare(T,c):
    u=c;L=[c]
    while T.ch[u]:
        if len(T.ch[u])>1: return None
        u=T.ch[u][0];L.append(u)
    return L
def two_last(s,kids,uselegs=True):
    T=s.T;v=T.v
    for c1,c2 in itertools.permutations(kids,2):          # c1 inner, c2 outer
        R=[w for w in kids if w not in (c1,c2)]
        if R:
            if not s.branch(v,R)[0]&1: continue
            XA,XB=s.line(v,R,0)
        else: XA,XB=[v],[]
        assert XA[0]==v;t=len(XA)-1;a=T.size[c1];c=T.size[c2];nC=s.N[c2];S2=s.S[c2];G1=s.G[c1]
        for kind in ('keep','swap'):
            i,g=(t,a-1-t-nC) if kind=='keep' else (a-1-t,a-1-t+nC)
            if 0<=i and S2>>i&1 and 0<=g<a and G1>>g&1:
                P,Q=s.line(c2,T.ch[c2],i);W=s.whole(c1,T.ch[c1],g)
                assert P[i]==c2 and W[g]==c1
                o=XA+(Q+W+P[::-1] if kind=='keep' else P+W+Q[::-1])+XB[::-1]
                if check(T,o) or len(o)<T.n: STATS[kind]+=1;return o
                raise AssertionError('wrong line')
        if uselegs and c1<c2:
            L1,L2=bare(T,c1),bare(T,c2)
            if L1 and L2 and len(L1)>=2 and len(L2)>=2:
                r=legs(len(L1),len(L2),t)
                if r:
                    loc={}
                    for L,P in ((L1,r[0]),(L2,r[1])):
                        for u,x in zip(L,P): loc[x]=u
                    o=XA+[loc[x] for x in range(1,a+c+1)]+XB[::-1];STATS['legs']+=1;return o
    return None
_finish=slots.Slots.finish
def finish(s):
    o=_finish(s)
    if o: return o
    T=s.T;v=T.v;L=T.lv[v]
    for lv in range(0,min(4,len(L)+1)):
        kids=T.br[v]+L[:lv]
        if len(kids)>=2:
            o=two_last(s,kids)
            if o:
                o=o+L[lv:]
                if len(o)==T.n: assert check(T,o),'WRONG LINE'
                return o
    return None
def install(): slots.Slots.finish=finish
