"""Independent Python check of chain.cpp (negative answers too): all (tree, rule-order) pairs for n<=9, mode 1 and 2, via level-by-level set expansion."""
import networkx as nx, subprocess, sys
from orders import *
from run import pars, solve_batch
def lines_ok(par,line):
    pos={v:i for i,v in enumerate(line)}; ds=[abs(pos[v]-pos[par[v]]) for v in line if v!=0]
    return sorted(ds)==list(range(1,len(line)))
def exists(p,mode):
    m=len(p)+1; par=[None]+list(p); front={(0,1)}
    for k in range(2,m):
        pass
    states={2:{(0,1)}}
    for k in range(2,m+1):
        if k not in states: continue
        for line in states[k]:
            if k==m: return True
            for g in range(k+1):
                nl=line[:g]+(k,)+line[g:]
                if lines_ok(par,nl): states.setdefault(k+1,set()).add(nl)
            if mode==2 and k+2<=m and par[k+1]<k:
                for g1 in range(k+1):
                    for g2 in range(g1,k+1):
                        for o in ((0,1) if g1==g2 else (0,)):
                            nl=[];
                            for i in range(k+1):
                                if i==g1 and i==g2: nl+= [k,k+1] if o==0 else [k+1,k]
                                elif i==g1: nl.append(k)
                                elif i==g2: nl.append(k+1)
                                if i<k: nl.append(line[i])
                            nl=tuple(nl)
                            if lines_ok(par,nl): states.setdefault(k+2,set()).add(nl)
    return m in states and len(states[m])>0
keys=set()
for n in range(4,10):
    for T in nx.nonisomorphic_trees(n):
        adj=[sorted(T[v]) for v in range(n)]
        for r in ALLRULES:
            for o in R(adj,r): keys.add(pars(adj,o))
keys=sorted(keys); bad=0
for mode in (1,2):
    c=solve_batch(keys,mode,10**7)
    for k,x in zip(keys,c):
        if (x==1)!=exists(k,mode): bad+=1; print("DISAGREE",k,mode,x)
print("checked",len(keys),"distinct parent arrays n<=9, both modes; disagreements:",bad)
