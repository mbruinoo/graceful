"""Referee B: closed rounds, own model. rounds_B.py k r leaves seconds : tries every split of the k ends and, for odd r, both ways of closing
(plain: same picture again; mirror: the mirror picture). Distances to the throat 1.. ; bracket length = d+d'-1 across; an old end at depth D: D+(ring nodes on its side)+d.
Every solution is replayed: 6 copies stacked, all lengths 1.. once."""
import sys
from ortools.sat.python import cp_model
def one(k,r,q,a,mirror,T):
    M=cp_model.CpModel();sd=[0]*a+[1]*(k-a);cnt=[0,0]
    for i in range(k):
        for j in range(r): s=sd[i]^(j+1)&1; s=(sd[i]+j+1)%2; cnt[s]+=1;cnt[1-s]+=q
    m=sum(cnt);D=[M.NewIntVar(0,m,'') for _ in range(k)];S={};B={};on=[[],[]];Le=[]
    for i in range(k):
        for j in range(r):
            s=(sd[i]+j+1)%2;S[i,j]=M.NewIntVar(1,cnt[s],'');on[s].append(S[i,j]);bl=[]
            Le.append(S[i,j]+S[i,j-1]-1 if j else D[i]+cnt[sd[i]]+S[i,0])
            for t in range(q): v=M.NewIntVar(1,cnt[1-s],'');B[i,j,t]=v;on[1-s].append(v);bl.append(v);Le.append(v+S[i,j]-1)
            for u,v in zip(bl,bl[1:]): M.Add(u<v)
    for s in(0,1): M.AddAllDifferent(on[s]); 
    M.AddAllDifferent(Le)
    for e in Le: M.Add(e<=m);M.Add(e>=1)
    after=[(sd[i]+r)%2 if not mirror else sd[i] for i in range(k)]
    if sorted(after)!=sorted(sd): return None
    X={}
    for i in range(k):
        for j in range(k):
            if after[j]==sd[i]: X[i,j]=M.NewBoolVar('');M.Add(S[j,r-1]==D[i]+1).OnlyEnforceIf(X[i,j])
    for i in range(k): M.AddExactlyOne([X[i,j] for j in range(k) if (i,j) in X]);M.AddExactlyOne([X[j,i] for j in range(k) if (j,i) in X])
    for s in(0,1):
        I=[D[i] for i in range(k) if sd[i]==s]
        if len(I)>1: M.AddAllDifferent(I)
    V=cp_model.CpSolver();V.parameters.max_time_in_seconds=T;V.parameters.num_workers=1;st=V.Solve(M)
    if st not in(cp_model.OPTIMAL,cp_model.FEASIBLE): return V.StatusName(st)
    g=V.Value;d0=[g(x) for x in D];S={z:g(v) for z,v in S.items()};B={z:g(v) for z,v in B.items()}
    # replay
    ends=[(sd[i],d0[i]) for i in range(k)];L=[];flip=0
    for c in range(6):
        L=[l+m for l in L];cc=cnt if not flip else cnt[::-1]
        role={}
        for i in range(k): role[(sd[i]^flip,d0[i])]=i
        new=[]
        for (s,d) in ends:
            i=role[s,d];L.append(d+cc[s]+S[i,0])
            for j in range(r):
                if j: L.append(S[i,j]+S[i,j-1]-1)
                for t in range(q): L.append(S[i,j]+B[i,j,t]-1)
            new.append(((s+r)%2,S[i,r-1]-1))
        ends=new;flip^=mirror
    ok=sorted(L)==list(range(1,6*m+1))
    row=[['.']*cnt[0],['.']*cnt[1]]
    for (i,j),v in S.items(): row[(sd[i]+j+1)%2][v-1]=chr(65+i)+str(j+1)
    for (i,j,t),v in B.items(): row[(sd[i]+j)%2][v-1]=chr(97+i)+str(j+1)
    return f'FOUND ring {m}, replay {"ok" if ok else "WRONG"}, ends {[("LR"[sd[i]],d0[i]) for i in range(k)]} : '+' '.join(row[0][::-1])+' | '+' '.join(row[1])
k,r,q,T=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
res=[]
for mir in ((0,1) if r%2 else (0,)):
    for a in range((k+1)//2,k+1):
        z=one(k,r,q,a,mir,T)
        if z: res.append(f'left {a}{" mirror" if mir else ""}: {z}')
        if z and z.startswith('FOUND'): break
    else: continue
    break
print(f'k={k} r={r} leaves={q}:','; '.join(res),flush=True)
