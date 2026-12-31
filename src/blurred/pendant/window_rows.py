"""PENDANT.md part 7: a window right after the fan, small width, filled by a solver.
usage: window_rows.py k outfile most_joins seconds tries e@row [e@row ...]      e = neighbours in T' minus 2; at most one node in a row
Pieces are checked together with the arcs of the fan: no cycle, at most one special node in a piece."""
import sys,json
from ortools.sat.python import cp_model
def counts(w,sp):
    M=max(sp)+1;r=[sp.get(i,0) for i in range(M)];e=[];t=0
    for x in r: t+=x;e.append(t)
    v=[1+x for x in e];d=[x%2 for x in v]
    while sum(a*b for a,b in zip(v,d)):            # balance law, Lemma 5
        z=sum(a*b for a,b in zip(v,d));i=next(i for i in range(1,M) if v[i]*z<0 or i==M-1);assert v[i];d[i]+=2
    D=[w+x for x in d];o=[(a+b)//2 for a,b in zip([w-1]+D,[0]+e)];W=[(a+b-c)//2 for a,b,c in zip([w-1]+D,D,r)]+[w];assert D[-1]==w==W[0] and e[-1]==-1
    return r,D,o,W
def pieces(k,J,sp,o):
    """walk through the graph; row 0 arcs of the fan: y+y' has P(y)+P(y') = w-2"""
    w=3**k;q=w//2;P=lambda x:sum((x//3**j%3+1)%3*3**j for j in range(k));I={P(x):x for x in range(w)};nb={}
    def ad(a,b): nb.setdefault(a,[]).append(b);nb.setdefault(b,[]).append(a)
    for i,s in enumerate(J):
        for a,b in s: ad((i,a),(i+1,b))
    for x in range(w):
        y=I[w-2-P(x)] if x!=q else x
        if x<y: ad((0,x),(0,y))
    S={(i,o[i]) for i in sp};seen=set()
    for a in nb:
        if a in seen: continue
        st=[a];seen.add(a);n=0;m=0;c=0
        while st:
            u=st.pop();n+=1;m+=len(nb[u]);c+=u in S
            for v in nb[u]:
                if v not in seen: seen.add(v);st.append(v)
        if m//2!=n-1 or c>1: return False
    return True
def solve(k,sp,joins,sec,seed):
    w=3**k;q=w//2;r,D,o,W=counts(w,sp);M=len(D);m=cp_model.CpModel();x=[];up=[{} for _ in range(M+1)];dn=[{} for _ in range(M+1)];js=[]
    for i in range(M):
        su={};x.append({})
        for a in range(W[i]):
            for b in range(W[i+1]):
                if o[i]<=a+b<o[i]+D[i]: v=m.NewBoolVar('');x[i][a,b]=v;su.setdefault(a+b,[]).append(v);dn[i].setdefault(a,[]).append(v);up[i+1].setdefault(b,[]).append(v)
        assert len(su)==D[i]
        for l in su.values(): m.AddExactlyOne(l)
    for i in range(M+1):
        for a in range(W[i]):
            u=sum(up[i].get(a,[]));d=sum(dn[i].get(a,[]))
            if i==0: m.Add(d==(2 if a==q else 1))
            elif i==M: m.Add(u==1)
            elif r[i] and a==o[i]: m.Add(u==1);m.Add(d==1+r[i])
            else: j=m.NewBoolVar('');js.append(j);m.Add(u+d==2);m.Add(u<=1+j)
    m.Add(sum(js)<=joins);s=cp_model.CpSolver();s.parameters.max_time_in_seconds=sec;s.parameters.num_workers=1;s.parameters.random_seed=seed
    st=s.Solve(m)
    if st not in(2,4): return s.StatusName(st)
    return [[list(e) for e,v in y.items() if s.Value(v)] for y in x],r,D,o,W
if __name__=='__main__':
    k,out,J,sec,tries=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);sp={int(a.split('@')[1]):int(a.split('@')[0]) for a in sys.argv[6:]}
    print(counts(3**k,sp))
    for t in range(tries):
        z=solve(k,sp,J,sec,t)
        if isinstance(z,str): print(t,z,flush=True);continue
        g=pieces(k,z[0],sp,z[3]);print(t,'pieces right' if g else 'pieces wrong',flush=True)
        if g: json.dump(dict(k=k,edges=z[0],r=z[1],D=z[2],o=z[3],W=z[4]),open(out,'w'));break
