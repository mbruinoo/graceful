# cover.py DIR N...: my own list of all rooted trees (built by multisets of branches, no networkx) against the tables of table.cpp.
# PD: every (T, v), v of largest degree, must occur with a P line.  UL-leaf at N+1: every tree on N+1 dots needs a leaf l with P(T-l, p).
import sys,itertools
from functools import lru_cache
from collections import defaultdict
sys.setrecursionlimit(9999)
@lru_cache(None)
def rooted(n):            # canonical strings of all rooted trees on n dots
    out=[]
    def go(left,mx,idx,acc):
        if left==0: out.append('('+''.join(sorted(acc,reverse=True))+')');return
        for s in range(min(left,mx),0,-1):
            R=rooted(s);st=idx if s==mx else len(R)-1
            for i in range(st,-1,-1): go(left-s,s,i,acc+[R[i]])
    if n==1:return ['()']
    go(n-1,n-1,len(rooted(n-1))-1,[]);return out
def parse(t):
    A=[];st=[]
    for c in t:
        if c=='(':
            A.append([]);i=len(A)-1
            if st:A[i].append(st[-1]);A[st[-1]].append(i)
            st.append(i)
        else:st.pop()
    return A
def enc(A,x,p=-1):return '('+''.join(sorted((enc(A,y,x) for y in A[x] if y!=p),reverse=True))+')'
def centre(A):
    n=len(A);size=[0]*n;best=[0]*n
    def f(x,p):
        size[x]=1;m=0
        for y in A[x]:
            if y!=p:f(y,x);size[x]+=size[y];m=max(m,size[y])
        best[x]=max(m,n-size[x])
    f(0,-1);b=min(best);return [x for x in range(n) if best[x]==b]
def free(A):return min(enc(A,c) for c in centre(A))
def main():
  for n in map(int,sys.argv[2:]):
    T={}
    for l in open(f'{sys.argv[1]}/t{n}'):
        q=l.split();T[q[0]]=(int(q[3]),int(q[4]))
    R=rooted(n);assert len(set(R))==len(R) and set(T)<=set(R)
    bad=[];pairs=0;near=0;fail=0
    good=defaultdict(list)      # tree on n+1 dots -> its good leaves (as class of (T-l,p))
    alltrees=defaultdict(set)
    for t in R:
        A=parse(t);D=max(map(len,A));ok=T.get(t,(0,0))[1]>0;fail+=not ok
        if len(A[0])==D:
            pairs+=1
            if not ok:bad.append(t)
        elif not ok:near=max(near,len(A[0])-D) if near else len(A[0])-D
        B=[list(a) for a in A]+[[0]];B[0].append(n);k=free(B);good[k]+=[ok]
    ul=[k for k,g in good.items() if not any(g)];ev=sum(not all(g) for g in good.values())
    print(f'{n} dots: rooted trees {len(R)}, without P {fail}; largest-degree pairs {pairs}, PD fails {len(bad)} {bad[:3]}; nearest failing root is {near} below | UL-leaf at {n+1} dots: trees {len(good)}, fails {len(ul)} {ul[:3]}, "every leaf" fails {ev}',flush=True)
if __name__=='__main__':main()
