#!/usr/bin/env python3 -B
"""Section 2 facts F1,F2,F3 and turn structure on every non-alternating deal in a deal file. usage: nonalt_check.py dealfile"""
import sys, collections
cnt=collections.Counter(); bad=collections.Counter()
for line in open(sys.argv[1]):
    v=list(map(int,line.split())); L,a,b,c=v[:4]; p=[0]+v[4:]; m=L+3
    kmax=0
    for i in range(1,L+1):
        if (p[i]>p[i-1])==(i%2==1): kmax=i
        else: break
    if kmax==L: continue
    k=kmax; lo=min(p[k-1],p[k]); hi=max(p[k-1],p[k]); D=hi-lo
    vis=set(p[:k+1]); q=p[k+1]
    turn='lo' if k%2==0 else 'hi'
    cnt['nonalt']+=1; cnt['turn '+turn]+=1
    if turn=='lo' and not q<lo: bad['q side']+=1
    if turn=='hi' and not q>hi: bad['q side']+=1
    U=[u for u in range(m+1) if (u<lo or u>hi) and u not in vis]
    F=[u for u in U if u in set(p[k+1:])]; f=len(F)
    if not 1<=f<=2: bad['F2: f in 1..2']+=1
    if q not in F: bad['q free']+=1
    if k+2<=L:
        r=p[k+2]
        if turn=='lo' and not r<lo: bad['F1 lo']+=1
        if turn=='hi' and not r>hi: bad['F1 hi']+=1
    cnt['f=%d'%f]+=1
    # after the turn, every later position is inside W or free
    for x in p[k+1:]:
        if not (lo<x<hi) and x not in F: bad['positions in W or F']+=1
    cnt['D=%d'%D]+=1
print(dict(cnt)); print('violations:',dict(bad) if bad else 'none')
