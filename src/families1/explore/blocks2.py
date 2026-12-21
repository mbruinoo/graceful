# core + two growing blocks; shapes: ('sep',gx,gy) x-block & y-block; ('xx',g1,g2) two x-blocks; interleaved 'xy','yx'
import sys
from blocks import grace, tree, zz, edges_t
def shaped(core, sh, t):
    kind,g1,g2=sh; out=[]; n=len(core)
    for g in range(n+1):
        if kind=='sep':
            if g==g1: out+=['x']*t
            if g==g2: out+=['y']*t
        elif kind=='xx':
            if g==g1: out+=['x']*t
            if g==g2: out+=['x']*t
        elif kind=='yy':
            if g==g1: out+=['y']*t
            if g==g2: out+=['y']*t
        elif g==g1: out+=(['x','y'] if kind=='xy' else ['y','x'])*t
        if g<n: out.append(core[g])
    return out
def ok_line(ln,L):
    l2,E2=edges_t(tree(L),ln); return grace(l2,E2)
def configs2(core,L,T=4,kinds=('sep','xx','xy','yx'),endB=True):
    n=len(core); sols=[]
    for kind in kinds:
        for g1 in range(n+1):
            for g2 in (range(n+1) if kind in ('sep',) else range(g1+1,n+1) if kind in ('xx','yy') else [None]):
                good=True
                for t in range(1,T+1):
                    ln=shaped(core,(kind,g1,g2),t)
                    if not ok_line(ln,L) or (endB and ln[0]!='B' and ln[-1]!='B'): good=False; break
                if good: sols.append((kind,g1,g2))
    return sols
