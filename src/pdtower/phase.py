#!/usr/bin/env python3
"""phase.py N: every line on paths (v inside or at the end, on slot 0) reachable from the single edge by leaf and pair steps, to N nodes, split at the moment the tower LEAVES the throat state
(throat state: a gap under every bracket, with a leg tip beside it). r = nodes at that moment. Prints: can a tower come back; for every r the largest number of steps after leaving, and the legs reached."""
import sys,collections,os
N=int(sys.argv[1]);K=int(os.environ.get('K','2'))   # K = most legs at v
# line: tuple p, p[c] = slot of next node towards v (p[0]=-1)
def ins(p,D,par):   # D sorted gaps in front of old slots, par: parent (new coordinates) of each new dot
    m=len(p);nw=[];new=[];i=0;o=0
    for x in range(m):
        while i<len(D) and D[i]==x:new.append(o);o+=1;i+=1
        nw.append(o);o+=1
    while i<len(D):new.append(o);o+=1;i+=1
    return nw,new
def tips(p):
    s=set(p);return [c for c in range(1,len(p)) if c not in s]
def ups(p):
    m=len(p);S=set();T=tips(p);tp=set(T)|({0} if sum(1 for x in p if x==0)<K else set())
    lo=[0]*m;hi=[0]*m
    for c in range(1,m):d=abs(c-p[c]);lo[d],hi[d]=min(c,p[c]),max(c,p[c])
    def tryit(D):
        us=set()
        for d in range(m-1,0,-1):
            e=d+sum(1 for g in D if lo[d]<g<=hi[d])
            if e in us:return
            us.add(e)
        j=len(D);fr=[d for d in range(1,m+j) if d not in us];nw,new=ins(p,D,None);inv={nw[x]:x for x in range(m)}
        base=[-1]*(m+j)
        for c in range(1,m):base[nw[c]]=nw[p[c]]
        for perm in ([fr] if j==1 else [fr,fr[::-1]]):
            opts=[[x for x in (n-l,n+l) if x in inv and inv[x] in tp] for n,l in zip(new,perm)]
            if j==1:ch=[(x,) for x in opts[0]]
            else:ch=[(x,y) for x in opts[0] for y in opts[1] if x!=y or inv[x]==0]
            for c in ch:
                q=base[:]
                for n,x in zip(new,c):q[n]=x
                if sum(1 for x in q if x==0)<=K:S.add((tuple(q),j))
    for g in range(1,m+1):tryit([g])
    for g in range(1,m+1):
        for h in range(g,m+1):tryit([g,h])
    return S
def throat(p):   # a tip beside a gap under every bracket (then it is one end of the bracket of length 1)
    m=len(p)
    l=max(min(c,p[c]) for c in range(1,m));h=min(max(c,p[c]) for c in range(1,m))
    if l>=h:return False
    T=set(tips(p));return any(g-1 in T or g in T for g in range(l+1,h+1))
def legs(p):
    out=[]
    for t in tips(p):
        k=0
        while t:t=p[t];k+=1
        out.append(k)
    return tuple(sorted(out,reverse=True))
if __name__=='__main__':
    lev=[{} for _ in range(N+3)];lev[2][(-1,0)]={(0,0)};back=0;res=collections.defaultdict(set);far=collections.Counter();cnt=collections.Counter()
    for m in range(2,N+1):
        for p,tags in lev[m].items():
            th=throat(p)
            if any(t[0] for t in tags):
                if th:back+=1
                for r,s in tags:
                    if r:far[r]=max(far[r],m-r);res[r].add(legs(p));cnt[r]+=1
            if m==N:continue
            for q,j in ups(p):
                if len(q)>N:continue
                tq=throat(q);T=lev[len(q)].setdefault(q,set())
                for r,s in tags:T.add((r,0) if r else ((0,0) if tq else (m,0)))
        if m>4:lev[m-3]={}
    print('lines outside the throat state that come back into it:',back)
    for r in sorted(far):print(f'left at r={r}: grows {far[r]} more nodes (limit {N-r}), lines {cnt[r]}, legs at the end',sorted(res[r],key=sum)[-4:])
