"""How full are the ring transitions s -> t?  For every (R, root r, port w): exact rule or statistics."""
import sys
from collections import Counter
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    C=Counter();tot=0;T=4
    for l in open(f'out/r{n}'):
        a=l.split();m=list(map(int,a[1:]));tot+=1
        m=[m[s]|m[n-1-s] for s in range(n)]
        for s in range(T+1):
            if s>=n:continue
            C[s,'some t<=4']+=(m[s]&31)>0
            for t in range(T+1):C[s,t]+=m[s]>>t&1
    print('n',n,'(R,r,w):',tot)
    for s in range(T+1):print('   s',s,'share with s->t, t=0..4:',' '.join('%.3f'%(C[s,t]/tot) for t in range(T+1)),' some: %.3f'%(C[s,'some t<=4']/tot))
