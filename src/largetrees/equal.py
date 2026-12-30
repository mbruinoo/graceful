# Three equal legs of even length a = 2A: two arrangements with leg c in three pieces. The first piece of leg c is taken
# short and constant (c0 = 1..4); the other three cut points are eliminated. What is left is a list
# of polyhedra in A, and z3 shows they cover every A >= 9.
import z3, itertools, time
from cover import systems, clean, eliminate
from cegar import parse
ARR=["k 2 2 3 order 21 10 22 1 20 11 0 bd 6 3 4 2 5 1 0","k 2 2 3 order 21 10 22 1 20 11 0 bd 6 4 3 2 5 1 0"]
A=z3.Int('A'); s=z3.Solver(); s.add(A>=14); used=[]; t0=time.time()
def subst(q,sub):
    r={}
    for k,v in q.items():
        if k in sub:
            for k2,v2 in sub[k].items(): r[k2]=r.get(k2,0)+v*v2
        else: r[k]=r.get(k,0)+v
    return r
def run():
    for n,line in enumerate(ARR):
        h,_=parse(line)
        for c0 in (1,2,3,4):
            for pa,pb,px in itertools.product((0,1),repeat=3):
                pc=(pa,pb,c0%2,px)
                base,alts,cutv=systems(h,(0,0,0),pc)
                sub={'B':{'A':1},'C':{'A':1},'X2':{'1':(c0-pc[2])//2}}
                base=clean([subst(q,sub) for q in base])
                if base is None: continue
                alts=[[[subst(q,sub) for q in ch] for ch in alt] for alt in alts]
                def rec(cons,m):
                    if s.check()!=z3.sat: return True
                    if m==len(alts):
                        for order in list(itertools.permutations(('X0','X1','X3')))+[None]:
                            r=eliminate(cons,order)
                            if r is None: continue
                            f=z3.And([z3.Sum([v*A for k,v in q.items() if k=='A'])+q.get('1',0)>=0 for q in r]) if r else z3.BoolVal(True)
                            if s.check(f)==z3.sat:
                                s.add(z3.Not(f)); used.append((n,c0,pa,pb,px,r))
                        return False
                    for alt in alts[m]:
                        c3=clean(cons+alt)
                        if c3 is not None and rec(c3,m+1): return True
                    return False
                if rec(base,0): return
run()
r=s.check()
print("equal even legs, a >= 28:", "COVERED" if r==z3.unsat else "open, e.g. a=%d"%(2*s.model()[A].as_long()), "with",len(used),"polyhedra;",round(time.time()-t0),"s")
for u in used[:40]: print(" arrangement",u[0],"c0",u[1],"parities",u[2],u[3],u[4],["%dA%+d>=0"%(q.get('A',0),q.get('1',0)) for q in u[5]])
