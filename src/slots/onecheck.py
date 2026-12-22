# all slots of a sample of branches on n nodes: one.cpp against sets.cpp, each found line checked
import random,subprocess
from feat2 import par
r=random.Random(3);L=[l.split() for l in open('out/all.txt')];L=[l for l in L if 8<=len(l[0])//2<=13];L=r.sample(L,1500);I=[]
for i,l in enumerate(L):
    p=par(l[0])
    for t in range(int(l[1])): I.append('%d %d %d %s'%(i,len(p),t,' '.join(map(str,p[1:]))))
o=subprocess.run(['out/one','100000000','1'],input='\n'.join(I),capture_output=True,text=True).stdout.split('\n');bad=0
for x in o:
    if not x: continue
    x=list(map(int,x.split()));l=L[x[0]];s=int(l[2])>>x[1]&1;bad+=s!=(x[2]==1) or x[2]<0
    if x[2]==1:
        p=par(l[0]);q=x[3:];bad+=q[0]!=x[1] or sorted(q[u]+q[p[u]] for u in range(1,len(p)))!=list(range(len(p)-1))
print('slots asked',len(I),'disagreements',bad)
