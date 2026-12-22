# closed round for k open arms, every spine node with 2 leaves that form a clean pair (clone lemma: any even number >= 2 then).  pairround.py k r a T [free]
# 'free': no cleanness asked.
import sys
from ortools.sat.python import cp_model
def solve(k,r,a,T=50,w=1,clean=True):
    M=cp_model.CpModel();side=[0]*a+[1]*(k-a);cnt=[0,0]
    for i in range(k):
        s=side[i]
        for j in range(r): s^=1;cnt[s]+=1;cnt[s^1]+=2
    m=sum(cnt);d={0:[],1:[]};S={};B={};br=[]
    def V(lo,hi):return M.NewIntVar(lo,hi,'')
    D=[V(0,max(cnt)-1) for i in range(k)]
    for i in range(k):
        s=side[i];prev=None
        for j in range(r):
            s^=1;q=V(1,cnt[s]);S[i,j]=q;d[s].append(q);ls=[]
            for t in(0,1):
                b=V(1,cnt[s^1]);B[i,j,t]=b;d[s^1].append(b);ls.append(b)
                x=V(1,m);M.Add(x==q+b-1);br.append(((q,b) if s==0 else (b,q),x,(i,j,t)))
            M.Add(ls[0]<ls[1])
            x=V(1,m)
            if j:M.Add(x==q+prev-1);e=(q,prev) if s==0 else (prev,q)
            else:M.Add(x==D[i]+cnt[side[i]]+q);o=D[i]+cnt[side[i]]+1;e=(q,o) if s==0 else (o,q)
            br.append((e,x,None));prev=q
    for s in(0,1):M.AddAllDifferent(d[s])
    M.AddAllDifferent([b[1] for b in br])
    for s in(0,1):
        I=[i for i in range(k) if side[i]==s]
        if len(I)>1:M.AddAllDifferent([D[i] for i in I])
        J=I if r%2==0 else [i for i in range(k) if side[i]!=s]
        X={(i,j):M.NewBoolVar('') for i in I for j in J}
        for i,j in X:M.Add(S[j,r-1]==D[i]+1).OnlyEnforceIf(X[i,j])
        for i in I:M.AddExactlyOne([X[i,j] for j in J])
        for j in J:M.AddExactlyOne([X[i,j] for i in I])
    if clean:
        # leaf dist y1<y2 on side s, lengths l1<l2 (same spine node, so order agrees)
        for i in range(k):
            s=side[i]
            for j in range(r):
                s^=1;ys=s^1;y1,y2=B[i,j,0],B[i,j,1];q=S[i,j]
                for e,x,own in br:
                    if own and own[:2]==(i,j):
                        # own brackets: c must be r: shorter one passes over none, longer one over the other: automatic
                        continue
                    z1,z2,c1,c2=[M.NewBoolVar('') for _ in range(4)]
                    for z,y in((z1,y1),(z2,y2)):M.Add(x>q+y-1).OnlyEnforceIf(z);M.Add(x<q+y-1).OnlyEnforceIf(z.Not())
                    for c,y in((c1,y1),(c2,y2)):M.Add(e[ys]>y).OnlyEnforceIf(c);M.Add(e[ys]<=y).OnlyEnforceIf(c.Not())
                    M.Add(z1+z2==c1+c2)
        # later rings: brackets from the open ends are shorter than everything here, so they may pass over no leaf
        for s in(0,1):
            J=[i for i in range(k) if (side[i]+r)%2==s]
            for j in J:
                for (i,jj,t),b in B.items():
                    if (side[i]+jj)%2==s:M.Add(b>S[j,r-1])
    X=cp_model.CpSolver();X.parameters.max_time_in_seconds=T;X.parameters.num_workers=w
    st=X.Solve(M)
    if st not in(cp_model.OPTIMAL,cp_model.FEASIBLE):return X.StatusName(st),m
    g=X.Value;row={0:['.']*cnt[0],1:['.']*cnt[1]}
    for i in range(k):
        s=side[i]
        for j in range(r):
            s^=1;row[s][g(S[i,j])-1]=f'{chr(65+i)}{j+1}'
            for t in(0,1):row[s^1][g(B[i,j,t])-1]=f'{chr(97+i)}{j+1}'
    return f"depths {[('lo' if side[i]==0 else 'hi',g(D[i])) for i in range(k)]}\n"+' '.join(row[0][::-1])+' | '+' '.join(row[1]),m
if __name__=='__main__':
    k,r,a=map(int,sys.argv[1:4]);R,m=solve(k,r,a,float(sys.argv[4]),clean='free' not in sys.argv);print('pairs k',k,'r',r,'low',a,'ring',m,sys.argv[5:],R)
