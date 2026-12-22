# hang a bare leg of r nodes on every node q of T': does R_p (ready lines) or I_p (line, node, gap) drop?  every v.
# python3 legs.py n r     tables from ../count/out/r<m> (see ../count/rows.cpp)
import sys; sys.path.insert(0,'../count'); from collections import defaultdict; from mono import parse,enc,nodes
n,r=int(sys.argv[1]),int(sys.argv[2])
def load(m):
    D={}
    for l in open('../count/out/r%d'%m):
        t=l.split()
        if t[7]!='0': D[t[6]]=(int(t[12]),int(t[13]),int(t[2]))
    return D
A=load(n); B=load(n+r); path=[False,[]]
for _ in range(r-1): path=[False,[path]]
S=defaultdict(lambda:[0,0,0,0,0,[],[]])
for s,(R,I,dv) in A.items():
    x=parse(s); seen=set()
    for q,par,d in list(nodes(x)):
        q[1].append(path); t=enc(x); q[1].pop()
        if t in seen: continue
        seen.add(t); R2,I2,_=B.get(t,(0,0,0)); e=S[min(dv,4)]; e[0]+=1
        if R2<R: e[1]+=1; e[5].append((R2/R,R,R2,s,t))
        if I2<I: e[2]+=1
        if R==0: e[4]+=1
        else:
            if R2==0: e[3]+=1
            e[6].append(R2/R)
for k in sorted(S):
    e=S[k]; w=sorted(e[6]); print("T' %d leg %d deg v %s | cases %d  R drops %d  I drops %d  positive to zero %d  (R=0 before: %d) | gain least %.2f median %.0f |"%(n,r,'%d'%k if k<4 else '4+',e[0],e[1],e[2],e[3],e[4],w[0],w[len(w)//2]),' '.join('%d>%d %s'%a[1:4] for a in sorted(e[5])[:3]))
