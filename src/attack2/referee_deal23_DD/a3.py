import sys, itertools, json
sys.path.insert(0,'.')
from rows import *
from cores import load, core_info
def build_core(d, rows):
    """Lemma 22.17 (A=3, hub on top): core d, rows = list of permutations; returns stems (paths, leaves) and m"""
    J=d['J']; A=3; q=d['q']
    T,B,s,beta,sh=core_info(d)
    D=sum(len(r) for r in rows)
    m=J*(A+q)+D
    shift_to_stem={}
    for i,t in enumerate(sh): shift_to_stem[t]=i
    assert len(shift_to_stem)==J
    stems=[]
    for (c1,c2,c3),lv,dl in d['core']:
        leaves=[(m-co) if same else co for same,co in lv]
        stems.append([[m-c1,c2,m-c3],leaves])
    for rho in rows:
        k=len(rho)
        # all positions in this row use positions 1..k ; but different rows must occupy disjoint coordinate blocks
        pass
    return stems,m,shift_to_stem,beta
def deal_core(d, rows):
    """rows concatenated into ONE jump multiset by block placement (union lemma): block b occupies positions off+1..off+k"""
    J=d['J']; stems,m,s2s,beta=build_core(d,rows)
    off=0
    for rho in rows:
        k=len(rho)
        for x in range(1,k+1):
            j=rho[x-1]-x
            if j not in s2s: raise ConstructionError("no hub with shift %d"%j)
            stems[s2s[j]][1].append(m-(beta+off+rho[x-1]))
        off+=k
    return [(tuple(p),l) for p,l in stems]
