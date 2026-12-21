# tot.py TREES RES [K]: adds up ends.cpp output per tree; names trees as spiders if they are; prints totals, trees without a line and the K poorest
import sys
T=[l.split('|')[0].split() for l in open(sys.argv[1]) if l.strip()];D={};cap=set()
for l in open(sys.argv[2]):
    q=l.split()
    if q[2]=='CAPPED': cap.add(int(q[0])); D.setdefault(int(q[0]),0)
    else: D[int(q[0])]=D.get(int(q[0]),0)+int(q[2])
def name(E):
    A={}
    for e in E:
        a,b=e.split('-');A.setdefault(a,[]).append(b);A.setdefault(b,[]).append(a)
    h=[x for x in A if len(A[x])>2]
    if len(h)!=1: return ' '.join(E)
    L=[]
    for y in A[h[0]]:
        p,c,k=h[0],y,1
        while len(A[c])==2: p,c=c,[z for z in A[c] if z!=p][0];k+=1
        L.append(k)
    return 'S(%s)'%','.join(map(str,sorted(L)))
K=int(sys.argv[3]) if len(sys.argv)>3 else 6
d=sorted((c,i) for i,c in D.items() if i not in cap or c>0)
print('trees',len(T),'decided or found',len(d),'undecided',sum(D[i]==0 for i in cap),'not run',len(T)-len(D),'| no line',sum(c==0 for c,i in d),'| poorest',*('%s:%d'%(name(T[i]),c) for c,i in d[:max(K,sum(c==0 for c,i in d))]))
