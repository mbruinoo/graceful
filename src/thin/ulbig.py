# ulbig.py FILE SEC [EDGES]: UL-leaf at scale. FILE: rooted bracket strings (or edge lists with EDGES). For every class of leaves l: P(T - l, p) by rug.cpp, SEC s each. Which leaf works, by degree of p and leg length
import sys,subprocess,os
from collections import defaultdict,Counter
from split_lib import parse,adj,enc
sys.setrecursionlimit(9999)
T=[]
for s in open(sys.argv[1]):
    s=s.strip()
    if not s: continue
    if len(sys.argv)>3:
        E=[tuple(map(int,e.split('-'))) for e in s.split()];A=[[] for _ in range(len(E)+1)]
        for a,b in E:A[a].append(b);A[b].append(a)
    else: A=adj(parse(s.split()[0])[0])
    T.append(A)
who=defaultdict(list)
for i,A in enumerate(T):
    for x in range(len(A)):
        if len(A[x])==1:
            p,q=x,A[x][0];l=1
            while len(A[q])==2: p,q=q,[z for z in A[q] if z!=p][0];l+=1
            k=enc([[z for z in a if z!=x] for a in A],A[x][0])
            if (i,l,len(A[q])) not in who[k]: who[k].append((i,l,len(A[q])))
r=subprocess.run(['./rug'],input='\n'.join(who),text=True,capture_output=True,env=dict(os.environ,SPARES='1',FIRST='1',SHOW='1',SEC=sys.argv[2])).stdout
open('out/ulbig.r','w').write(r);ok=set();c=Counter();ng=Counter();mx=defaultdict(int)
for ws in who.values():
    for i,l,d in ws: mx[i]=max(mx[i],l)
for l in r.split('\n'):
    if not l: continue
    f=' missing 0 ' in l
    for i,L,d in who[l.split()[0]]:
        k='tip of a longest bare leg' if L==mx[i] else 'other leaf'
        c[k,f]+=1
        if f: ok.add(i)
print(sys.argv[1],'trees',len(T),'with a good leaf',len(ok),'|',*('%s: found %d of %d;'%(k,c[k,True],c[k,True]+c[k,False]) for k in('tip of a longest bare leg','other leaf')),'| no leaf found: n',*(len(T[i]) for i in range(len(T)) if i not in ok))
