# cover_m.py out-of-starts.. : path lengths reached by the starts (depth t gives steps of 2t+1), for legs A, by leaves already on v in the start and greatest depth.
import sys
from collections import defaultdict
G=defaultdict(set); mm=defaultdict(int); plain=defaultdict(set)
for f in sys.argv[1:]:
    for l in open(f):
        p=l.split('|'); w=p[0].split(); i=w.index('l'); A=tuple(map(int,w[1:i])); L=int(w[i+1]); m=int(w[i+3]); mm[A,L]=max(mm[A,L],m)
        for t,g in enumerate(p[1].split()):
            if g=='3': G[A,L].add((m,t))
            if g!='0': plain[A,L].add((m,t))
f=lambda X,T:[m for m in range(1,300) if not any(t<=T and m>=a and (m-a)%(2*t+1)==0 for a,t in X)]
sh=lambda x:x if len(x)<12 else 'many'
for A,L in sorted(G|plain,key=lambda x:(x[1],len(x[0]),x)):
    print('legs',A,'leaves in start',L,'searched m<=',mm[A,L],'| missing with a good tip: depth<=1',sh(f(G[A,L],1)),' <=2',sh(f(G[A,L],2)),' <=3',sh(f(G[A,L],3)),'| any line, depth<=1 missing',sh(f(plain[A,L],1)))
