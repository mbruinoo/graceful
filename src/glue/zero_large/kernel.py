#!/usr/bin/env python3
"""Small kernels with p on 0 and v on N (numbers after turning the labelling over).
Find placements of the kernel's nodes, for ALL large N of a residue class, whose numbers are the lengths.
For node u with parent w the length |w-u| is the number of node pi(u).  For every permutation pi and every
choice of signs this is a linear system in the numbers and N.  Print the systems that have solutions with every
number a fixed positive share of N, and integer solutions for every residue asked.
  python3 kernel.py NAME RESIDUES MOD     e.g.  kernel.py K1 1,3,5,7 8 [first]
Nested lists: a node is the list of its children; the kernel is (children of v, non-leaf children of p)."""
import sys, itertools, random
from fractions import Fraction as Q
L=[]
FIRST='first' in sys.argv      # stop at the first system that serves every residue
K={'K1':([[[[L]]]],[]), 'K2':([[L],[[L],L]],[]), 'K3':([[[[[L]]]]],[]), 'K4':([[[[[L],L]]]],[]),
   'K5':([[L,L,L],[L]],[]), 'K6':([[[L,L]],L],[]), 'K7':([[L],L],[[L,L]]),
   'leg':([[L]],[]), 'two':([[L],[L]],[]), 'K9':([[L],[L],L],[]), 'K8':([[L,L,L],[L,L,L]],[])}
# Nodes that must be even: a leaf of such a node has been left out of the kernel and gets half its number.
EVEN={'K2':[5],'K4':[5],'K6':[4],'K7':[2]}
def flat(k):
    par=[]
    def rec(t,w):
        par.append(w); i=len(par)-1
        for c in t: rec(c,i)
    for c in k[0]: rec(c,'v')
    for e in k[1]: rec(e,'p')
    return par
def reduce(rows,r):
    for piv,row in rows:
        if r[piv]: 
            c=r[piv]; r=[a-c*b for a,b in zip(r,row)]
    return r
def search(par,cb):
    m=len(par)     # unknown 0..m-1, column m = coefficient of N; row means sum=0
    def vec(w):
        r=[Q(0)]*(m+1)
        if w=='v': r[m]=Q(1)
        elif w!='p': r[w]=Q(1)
        return r
    def go(u,used,rows,ineq):
        if u==m: cb(rows,ineq); return
        w=par[u]; a=vec(w); b=vec(u)
        for s in ((1,) if w=='v' else (-1,) if w=='p' else (1,-1)):
            d=[s*(x-y) for x,y in zip(a,b)]
            for t in range(m):
                if used>>t&1: continue
                r=[x-y for x,y in zip(d,vec(t))]
                r=reduce(rows,r); piv=next((i for i in range(m) if r[i]),None)
                if piv is None:
                    if r[m]: continue
                    new=rows
                else:
                    c=r[piv]; r=[x/c for x in r]
                    new=[(p,[x-R[piv]*y for x,y in zip(R,r)]) for p,R in rows]+[(piv,r)]
                go(u+1,used|1<<t,new,ineq+[d])
    go(0,0,[],[])
def run(name,res,mod,show=6):
    par=flat(K[name]); m=len(par); found=[]; rnd=random.Random(1)
    def cb(rows,ineq):
        piv=dict(rows); free=[i for i in range(m) if i not in piv]
        ok={}
        for r0 in res:
            N=mod*1260+r0
            for _ in range(4000 if free else 1):
                x=[None]*m
                for i in free: x[i]=rnd.randrange(N//40,N)
                good=True
                for i,R in piv.items():
                    val=-R[m]*N-sum(R[j]*x[j] for j in free)
                    if val.denominator!=1 or not N//40<=val<N: good=False;break
                    x[i]=int(val)
                if good and all(x[i]%2==0 for i in EVEN.get(name,[])) and len(set(x+[x[i]//2 for i in EVEN.get(name,[])]))==m+len(EVEN.get(name,[])) and N not in x and all(sum(a*b for a,b in zip(d,x+[N]))>0 for d in ineq): ok[r0]=x;break
        if len(ok)==len(res) and FIRST: print(name,'parents',par,'free',free,{i:[str(-R[j]) for j in free]+['N*'+str(-R[m])] for i,R in piv.items()},ok); sys.exit()
        if ok: found.append((len(free),{i:[str(-R[j]) for j in free]+['N*'+str(-R[m])] for i,R in piv.items()},free,ok))
    search(par,cb)
    found.sort(key=lambda f:(-len(f[3]),-f[0]))
    cov=set().union(*[set(f[3]) for f in found]) if found else set()
    print(name,'parents',par,'residues covered',sorted(cov),'of',res,'mod',mod,'; systems',len(found))
    for f in found[:show]: print('   free',f[2],f[1],f[3])
if __name__=='__main__':
    run(sys.argv[1],[int(x) for x in sys.argv[2].split(',')],int(sys.argv[3]))
