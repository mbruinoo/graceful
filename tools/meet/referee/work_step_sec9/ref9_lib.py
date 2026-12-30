# referee checks for section 9 of step_B_30dec.md (A-cordial); own code, stdlib only
import itertools as it, random, math, sys

class G:
    def __init__(s,*mods):
        s.mods=mods; s.el=list(it.product(*[range(d) for d in mods])); s.k=len(s.el)
        s.ix={e:i for i,e in enumerate(s.el)}
        s.add=[[s.ix[tuple((a+b)%d for a,b,d in zip(x,y,mods))] for y in s.el] for x in s.el]
        s.neg=[next(j for j in range(s.k) if s.add[i][j]==0) for i in range(s.k)]
        s.exp=math.lcm(*mods)
    def mul(s,c,a): return s.ix[tuple(c*v%d for v,d in zip(s.el[a],s.mods))]
    def sum(s,pairs):
        r=0
        for c,a in pairs: r=s.add[r][s.mul(c,a)]
        return r

