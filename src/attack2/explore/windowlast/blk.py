import sys; sys.dont_write_bytecode=True
from ortools.sat.python import cp_model
from check import check
def solve(m,k,allowO=None,forceO=None,T=60,workers=4,seed=0,pieces=False,sumonly=False,extra=None,hint=None):
    lo,hi=m+1,m+2*k; L=range(lo,hi+1)
    M=cp_model.CpModel()
    cand=[z for z in L if (allowO is None or z in allowO)]
    isO={z:(M.NewBoolVar(f'o{z}') if z in cand else None) for z in L}
    legs={}
    for o in cand:
        for d in cand:
            u=o+d
            if u<=hi: legs[o,d,1]=M.NewBoolVar('')
            u=o-d
            if not sumonly and u>d and u>=lo: legs[o,d,-1]=M.NewBoolVar('')
    byO={z:[] for z in L}; byD={z:[] for z in L}; byI={z:[] for z in L}
    for (o,d,s),v in legs.items():
        byO[o].append(v); byD[d].append(v); byI[o+s*d].append(v)
    for z in L:
        oz=isO[z] if isO[z] is not None else 0
        M.Add(sum(byO[z])==oz); M.Add(sum(byD[z])==oz); M.Add(sum(byI[z])+oz==1)
        if forceO is not None and isO[z] is not None: M.Add(isO[z]==(1 if z in forceO else 0))
    M.Add(sum(v for v in isO.values() if v is not None)==k)
    if extra: extra(M,isO,legs)
    if pieces:
        cont=[]
        for (o,d,s),v in legs.items():
            w=legs.get((o+1,d+1,s))
            if w is not None:
                c=M.NewBoolVar(''); M.AddImplication(c,v); M.AddImplication(c,w); cont.append(c)
            w=legs.get((o+1,d-1,s))
            if w is not None and s==-1:
                c=M.NewBoolVar(''); M.AddImplication(c,v); M.AddImplication(c,w); cont.append(c)
        M.Maximize(sum(cont))
    if hint:
        for key,v in legs.items(): M.AddHint(v, key in hint)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=T; S.parameters.num_workers=workers; S.parameters.random_seed=seed
    st=S.Solve(M)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        out=[(o+s*d,o) for (o,d,s),v in legs.items() if S.Value(v)]
        ok=check(m,k,out); assert ok[0],ok
        return out, S.StatusName(st), (S.ObjectiveValue() if pieces else None)
    return None, S.StatusName(st), None
def show(m,k,legs):
    lab={}
    for u,o in legs: lab[o]='O'; lab[u]='s' if u>o else 'd'
    return ''.join(lab[z] for z in range(m+1,m+2*k+1))
def legstr(legs):
    return ' '.join(f'{o}+{u-o}' if u>o else f'{o}-{o-u}' for u,o in sorted(legs,key=lambda l:l[1]))
