#!/usr/bin/env python3
"""stack.py : the two-stack machine (README of this folder, WRITEUP section 2). Reads rooted trees as nested tuples in code; finder for tests.
State: stacks L,H of placed nodes, pointers a,b. From L[a]: push on H and b+=1, or push on L and b-=1. Mirror from H[b]."""
import sys
def P(s):                      # "(()(()))" -> nested sorted tuple
    st=[[]]
    for ch in s:
        if ch=='(': st.append([])
        else: k=tuple(sorted(st.pop())); st[-1].append(k)
    return st[0][0]
def size(t): return 1+sum(map(size,t))
def solve(t,limit=10**7,all_=False):
    n=size(t); dead=set(); sols=[]; tr=[]
    def go(L,H,a,b,placed):
        if placed==n: sols.append(list(tr)); return not all_
        key=(L,H,a,b)
        if key in dead or len(dead)>limit: return False
        dead.add(key)
        for side in 'LH':
            X,Y,i,j=(L,H,a,b) if side=='L' else (H,L,b,a)
            if not(0<=i<len(X)) or not X[i]: continue
            for c in sorted(set(X[i])):
                k=list(X[i]); k.remove(c); X2=X[:i]+(tuple(k),)+X[i+1:]
                for mv in 'XS':                   # cross / same
                    if mv=='X': nX,nY,nj=X2,Y+(c,),j+1
                    else: nX,nY,nj=X2+(c,),Y,j-1
                    if nj<0 : continue
                    tr.append((side,i,mv,c)); 
                    if side=='L': r=go(nX,nY,i,nj,placed+1)
                    else: r=go(nY,nX,nj,i,placed+1)
                    if r: return True
                    tr.pop()
        return False
    go((t,),(),0,-1,1); return sols
def show(t,tr):
    f=lambda c:'('+''.join(map(f,c))+')'
    return ' '.join('%s%d%s%s'%(s,i,'>' if m=='X' else '=',f(c)) for s,i,m,c in tr)
if __name__=='__main__':
    for s in sys.argv[1:]:
        t=P(s); r=solve(t); print(s,size(t),show(t,r[0]) if r else None)
