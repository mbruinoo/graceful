#!/usr/bin/env python3
"""Referee A: the three numbers of section 1 (lobster_middle_low.md) read out of jump.txt with my own reader, and for every layout the arithmetic of
section 2.3 of the old proof on the core as printed: free sums = cut sums, ends on p and p+1.  Spots: S0 beginning, S1 end, S2 after the jump, S3 before it."""
import sys,itertools
sys.setrecursionlimit(10000)
own=lambda l:2 if l=='2' else 1
oth=lambda l:0 if l=='0' else 1
def cnt(w,s):  # nodes on (side 0, side 1) if the first letter stands on side s
    c=[0,0]
    for l in w: c[s]+=own(l); c[1-s]+=oth(l); s=1-s
    return c
def tree(w,s,nodes,edges):
    prev=None; ids=[]
    for l in w:
        me=len(nodes); nodes.append(s); ids.append(me)
        if prev is not None: edges.append((prev,me))
        if l!='0': nodes.append(1-s); edges.append((me,me+1))
        if l=='2': nodes.append(s); edges.append((me+1,me+2))
        prev=me; s=1-s
    return ids
f=iter(open(sys.argv[1]).read().split()); st=dict(layouts=0,imposs=0,letters=0,core=0,before=0,after=0,maxplace=0,bad=0); ex=[]
def rec(A,E,af,bf):
    t=next(f)
    if t=='X':
        st['imposs']+=1
        if not any('000' in z for z in (A,E,bf+'2'+af)): st['bad']+=1
        return
    if t[0]=='S':
        for c in '012':
            rec(A+c if t=='S0' else A, c+E if t=='S1' else E, af+c if t=='S2' else af, c+bf if t=='S3' else bf)
        return
    assert t=='L',t
    u,v=next(f),next(f); j,d1,d2,e,h=[int(next(f)) for _ in range(5)]; g=next(f)
    st['layouts']+=1; st['letters']=max(st['letters'],len(A+E+af+bf)); ok=A.startswith(u) and E.endswith(v) and u and v
    # cut j letters after the spot just before the jump letter 2 (side 0); j<0: before it
    mid='2'+af
    tau=cnt(mid[:j],0)[0] if j>=0 else -cnt(bf[j:],(-j)%2)[0]
    ok=ok and -len(bf)<=j<=len(mid)
    i=cnt(u,0)[0]-tau            # a(M1)=p-i
    m=j%2                        # side of the first letter of M2 (jump letter on side 0)
    s1=1-m                       # side of the last node of M1
    su=(len(u)-1)%2; sv=(1-(len(v)))%2 if False else (len(v)-1)%2   # last letter of w on side 0
    N,Ed=[],[]; a=tree(u,0,N,Ed); b=tree(v,sv,N,Ed); pl=[int(x,36) for x in g]
    c=[N.count(0),N.count(1)]; n=sum(c)
    if len(pl)!=n: raise SystemExit('format: %s'%g)
    fill=sorted((s,x) for s,x in zip(N,pl))==[(0,x) for x in range(c[0])]+[(1,x) for x in range(c[1])]
    sums=[pl[x]+pl[y] for x,y in Ed]; miss=set(range(n-1))-set(sums)
    ok=ok and fill and len(set(sums))==n-2 and len(miss)==1 and pl[a[0]]==i and pl[b[-1]]==i+1
    # M1: first node on side 1-su with depth d1, last node side s1 depth d2 ; M2: first node side m place e, last node side 1-sv place h
    def pair(x,y,same): return 0<=min(x,y)<=4 and max(x,y)<=5 and (min(x,y)>0 or max(x,y)==5) and not (same and x==y)
    ok=ok and pair(d1,d2,(1-su)==s1) and pair(e,h,m==1-sv)
    cut=sorted([pl[a[-1]]-d1, c[m^1^0]*0+c[1-s1]+e-d2, 1+c[1-sv]+h+pl[b[0]]]); free=sorted([0,min(miss)+1,n])
    if cut!=free: ok=False
    if not ok:
        st['bad']+=1
        if len(ex)<3: ex.append((A,E,bf,af,u,v,j,d1,d2,e,h,g,i,cut,free))
    st['core']=max(st['core'],n); st['before']=max(st['before'],i); st['after']=max(st['after'],c[0]-i); st['maxplace']=max(st['maxplace'],d1,d2,e,h)
rec('','','','')
assert next(f,None) is None
print(st); print(ex)
print('M1 keeps at least p-%d, M2 at least A-p-%d nodes on side 0'%(st['before'],st['after']))
