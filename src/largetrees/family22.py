# The one infinite family that needs a leg in three pieces: legs 2, 2, c. One arrangement, with the first two pieces of
# the long leg fixed at 4 nodes and 1 node, works for every c >= 14 except c = 18 (which has cut points 6, 8).
import z3
from cover import systems
from cegar import parse
h,_=parse("k 1 1 3 order 22 20 0 21 10 bd 3 4 2 1 0")
C=z3.Int('C')
def val(e,env): return z3.Sum([v*env[k] for k,v in e.items() if k!='1'])+e.get('1',0)
for parity in (0,1):                       # c = 2C + parity
    cuts=(4,5); pc=tuple(x%2 for x in cuts)
    base,alts,cutv=systems(h,(0,0,parity),pc)
    env={'A':z3.IntVal(1),'B':z3.IntVal(1),'C':C,'X0':z3.IntVal(cuts[0]//2),'X1':z3.IntVal(cuts[1]//2)}
    ok=[val(q,env)>=0 for q in base]+[z3.Or([z3.And([val(q,env)>=0 for q in ch]) for ch in alt]) for alt in alts]
    s=z3.Solver(); s.add(2*C+parity>=14, 2*C+parity!=18, z3.Not(z3.And(ok)))
    print("c = 2C+%d, c >= 14, c != 18:"%parity, "works for every c" if s.check()==z3.unsat else "fails, e.g. c=%s"%(2*s.model()[C].as_long()+parity))
