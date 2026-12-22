# remarks.py N : checks on every graceful line with the root on slot 0, up to N dots, of
#  (a) a throat line with leaf w (parent q) beside the throat exists for (T, w) iff one with q beside the throat exists for (T - w, q)  [root not w]
#  (b) spiders rooted at the centre: which leg dots w split off (upper part has a throat line beside w, root on slot 0)
#  (c) a new spare outside the far end: every set of at most 2 old leaves leaves a graceful line iff it did before
#  (d) end leaf strips off: for a line with a leaf l on slot 0, sets S of other leaves leave a graceful line iff they do after l is taken off
#  (e) doubling a leaf that peels alone in a line serving every leaf up to symmetry: smallest line where the doubled line no longer does
import sys
from itertools import combinations
from corollary_lib import lines,gr,an,served
N=int(sys.argv[1]);thr={};tot={'a':0,'c':0,'d':0,'e':0};bad={'a':0,'c':0,'d':0};e0=None
for m in range(2,N+1):
    for e in lines(m):
        for g in range(1,m):
            if all(x<g<=y for x,y in e):
                for w in (g-1,g):thr.setdefault(an(e,m,w)[2],(m,e,w))
        lf=an(e,m)[0]
        f=e+((0,m),)
        for S in [(x,) for x in lf]+list(combinations(lf,2)):
            tot['c']+=1;bad['c']+=gr(f,m+1,S)!=gr(e,m,S)
        # (d) add a new end leaf l hung on the dot at slot 0: mirror so that l is on slot 0
        h=tuple((m-1-b+1,m-1-a+1) for a,b in e)+((0,m),)
        for S in [(x,) for x in lf]+list(combinations(lf,2)):
            tot['d']+=1;bad['d']+=gr(h,m+1,tuple(m-x for x in S))!=gr(e,m,S)
        L,k,_=an(e,m);s=served(e,m,L)
        if m<=9 and {k[x] for x in L}=={k[x] for x in s}:
            for y in L:
                if gr(e,m,(y,)):
                    q=[a+b-y for a,b in e if y in(a,b)][0];p=y+1 if q<y else y
                    if any(q==0 for _ in [0]) :continue
                    t=lambda z:z if z<p else z+1
                    d=tuple((t(a),t(b)) for a,b in e)+(tuple(sorted((t(q),p))),);tot['e']+=1
                    assert gr(d,m+1)
                    L2,k2,c2=an(d,m+1);s2=served(d,m+1,L2)
                    if {k2[x] for x in L2}!={k2[x] for x in s2} and e0 is None:e0=(m,e,'double slot',y,c2)
def strip(c):# '[]' leaf mark -> mark moved to the parent
    i=c.index('[]');P=[];st=[]
    for ch in c:
        if ch in'([':P.append((st[-1] if st else -1,ch));st.append(len(P)-1)
        else:st.pop()
    w=[j for j,x in enumerate(P) if x[1]=='['][0];C={j:[] for j in range(len(P))}
    for j,(p,_) in enumerate(P):
        if p>=0 and j!=w:C[p].append(j)
    q=P[w][0];f=lambda v:('[' if v==q else '(')+''.join(sorted(map(f,C[v])))+')'
    return f(0)
# all marked rooted trees with the mark on a leaf, from the lines' own trees and from the smaller ones by adding a leaf at the mark
import functools
M=[c for c in thr if '[)' in c and c!='[)']
def leafmarked(c):return '[)' in c
def strip2(c):return strip(c.replace('[)','[]').replace(')',')'))
def addleaf(c):# mark moves from q to a new leaf below it
    i=c.index('[');st=0
    P=[];s=[]
    for ch in c:
        if ch in'([':P.append((s[-1] if s else -1,ch));s.append(len(P)-1)
        else:s.pop()
    q=[j for j,x in enumerate(P) if x[1]=='['][0];C={j:[] for j in range(len(P)+1)}
    for j,(p,_) in enumerate(P):
        if p>=0:C[p].append(j)
    w=len(P);C[q].append(w);f=lambda v:('[' if v==w else '(')+''.join(sorted(map(f,C[v])))+')'
    return f(0)
for c,(m,e,w) in thr.items():
    if leafmarked(c) and m>2:tot['a']+=1;bad['a']+=strip2(c) not in thr
    if m<N:tot['a']+=1;bad['a']+=addleaf(c) not in thr
print('checked',tot,'violations',bad);print('(e) smallest',e0)
def spider(legs):return '('+''.join(sorted('('*l+')'*l for l in legs))+')'
from itertools import combinations_with_replacement as cw
ok=set()
for k in (3,4):
    for legs in cw(range(1,N-1),k):
        if sum(legs)+1>N:continue
        for i in range(k):
            for d in range(1,legs[i]):# w at depth d of leg i; upper part = other legs + a leg of d edges, mark on its tip
                o=[legs[j] for j in range(k) if j!=i];f='('*d+'[)'[0:0]
                leg='('*(d-1)+'['+')'*d
                c='('+''.join(sorted(['('*l+')'*l for l in o]+[leg]))+')'
                if c in thr:ok.add((legs,'others all 1' if set(o)=={1} else 'OTHER'))
                elif set(o)=={1}:ok.add((legs,'MISSING'))
print('spiders that split at a leg dot:',sorted(ok))
