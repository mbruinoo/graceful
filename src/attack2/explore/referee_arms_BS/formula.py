# check I(v) = (min(A,L),max(A,L)] with A=(j+1)w, L=(s-1-j)w+c, c in [0,w], by definition on the labelling
from check import *
for s in range(1,8):
  for p in range(0,25):
    k=2*p+1; w=p+1; E,m,kinds=labelling(s,p)
    ln={b:abs(a-b) for a,b in E if a!=0}
    Tl=[l for l in sorted(kinds) if kinds[l]=='T']; Bl=[l for l in sorted(kinds) if kinds[l]=='B']
    idx={l:i+1 for i,l in enumerate(Tl)}
    for v in Bl:
        i=v-p; j=(i-1)//k
        pa={b:a for a,b in E if a!=0}
        def over(wl): a=pa[wl]; return min(a,wl)<v<max(a,wl)
        I={idx[wl] for wl in Tl if over(wl)!=(ln[wl]>ln[v])}
        A=(j+1)*w; L=sum(1 for wl in Tl if ln[wl]>ln[v]); c=L-(s-1-j)*w
        assert 0<=c<=w and A==sum(1 for wl in Tl if wl<v)
        assert I==set(range(min(A,L)+1,max(A,L)+1)),(s,p,v)
print('formula for I(v), A, L, c-range OK')
