# two marks: share of (slot, place) pairs reached among those balance allows, by distance; the corner (b on slot 0..m-1, q within m of the gap)
import sys
from collections import Counter,defaultdict
c=defaultdict(Counter);ex=defaultdict(list)
for fn in sys.argv[1:]:
    for l in open(fn):
        m,f,g,d,J,B=l.split();n=m.count('(');f,g,d=int(f),int(g),int(d);J,B=int(J,16),int(B,16);assert J&~B==0,l
        s=f if d%2==0 else g;x=c[n,min(d,3)];x['sets']+=1;x['pairs']+=bin(B).count('1');x['got']+=bin(J).count('1');x['same']+=J==B
        cor=lambda X,t,e: e<s and X>>(t*s+s-1-e)&1
        if d==1: h='c1' if cor(J,0,0) else 'no'
        else: h='c1' if cor(J,0,0) else 'no'
        if cor(B,0,0): x['corner allowed']+=1;x['corner']+=h=='c1'
        else: x['corner barred']+=1
        k=[all(any(cor(J,t,e) for e in range(z)) for t in range(z) if t<f) for z in (1,2,3)]
        for z in (0,1,2): x['K%d'%(z+1)]+=k[z]
        k0=[any(cor(J,0,e) for e in range(z)) for z in (1,2,3,4)]
        for z in range(4): x['L%d'%(z+1)]+=k0[z]
        if not k0[1] and len(ex[n,d])<5: ex[n,d].append(m)
for n,d in sorted(c):
    x=c[n,d];q=x['sets']
    if n>5: print('n %d distance %s: sets %d, pairs %.1f%%, same %.1f%%, corner %.1f%% | b on 0, q within 1,2,3,4 of the gap: %s | b on each of 0..m-1, q within m, m=1,2,3: %s'%(n,d if d<3 else '3+',q,100*x['got']/x['pairs'],100*x['same']/q,100*x['corner']/max(1,x['corner allowed']),' '.join('%.1f'%(100*x['L%d'%z]/q) for z in(1,2,3,4)),' '.join('%.1f'%(100*x['K%d'%z]/q) for z in(1,2,3))))
print({k:v for k,v in ex.items() if k[0]>10 and k[1]<4})
