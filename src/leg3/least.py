# cases with the least gain, deg v >= 3.   python3 least.py n r
import sys; sys.path.insert(0,'../count'); from mono import parse,enc,nodes
n,r=int(sys.argv[1]),int(sys.argv[2])
def load(m):
    D={}
    for l in open('../count/out/r%d'%m):
        t=l.split()
        if t[7]!='0' and int(t[2])>=3: D[t[6]]=int(t[12])
    return D
A=load(n);B=load(n+r);path=[False,[]];E=[]
for _ in range(r-1): path=[False,[path]]
for s,R in A.items():
    x=parse(s);seen=set()
    for q,par,d in list(nodes(x)):
        q[1].append(path);t=enc(x);q[1].pop()
        if t not in seen: seen.add(t);E.append((B.get(t,0)/R if R else 9e9,R,B.get(t,0),s,t))
E.sort(); print('T\' %d leg %d'%(n,r)); [print('  %.2f  %d > %d  %s  %s'%e) for e in E[:7]]
