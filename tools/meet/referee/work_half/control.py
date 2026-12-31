"""Control: the slot/tag identity of section 3 must break if the pairing is spoilt."""
from row import *
seq=build(200,14,"even",7,0); R=solve(seq,14,0,"row"); law=hublaws(R)
print("law gap, plan as written:           %.2e"%laws_equal(R,law)[0])
bad={}
for a in R['hubs']:   # high hubs' pair contacts spread in dP instead of dQ (and low in dQ)
    out=[]
    for st,sd,m,give in law[id(a)]:
        other=(R['p'] if sd else R['q'])[st]
        if not a['low'] and len(st): m=other*m.sum()/max(other.sum(),1e-12)
        out.append((st,sd,m,give))
    bad[id(a)]=out
print("control, high hubs spread otherwise: %.2e"%laws_equal(R,bad)[0])
