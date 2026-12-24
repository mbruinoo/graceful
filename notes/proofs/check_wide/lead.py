"""Own lead: which unsettled demands are explained by the exact sum?
Delta = (sum of all edge sums) - (0 + 1 + ... + (n-2)), over the integers. An alpha-labelling has Delta = 0; under the joining rule Delta adds up exactly.
A demand is "excluded by the exact sum" if no filling (places only, sums may repeat) that meets it has Delta = 0.
lead.py sample N K seed : K random words with N nodes outside class U, as "word v" lines for base.cpp
lead.py test < output of base.cpp"""
import sys,random,collections,functools
from wordlist_lib import cls,tree
@functools.lru_cache(None)
def sums(places,k3,k1):
    """set of (sum over k3 places) - (sum over k1 other places), as a frozenset"""
    st={(0,0):{0}}
    for p in places:
        new=collections.defaultdict(set)
        for (i,j),s in st.items():
            new[i,j]|=s
            if i<k3: new[i+1,j]|={x+p for x in s}
            if j<k1: new[i,j+1]|={x-p for x in s}
        st=new
    return frozenset(st.get((k3,k1),()))
def possible(w,v,t,f,l):
    L,side,step,E,lf=tree(w);n=len(side);S=[side.count(0),side.count(1)];deg=[0]*n
    for a,b in E: deg[a]+=1;deg[b]+=1
    C=(n-1)*(n-2)//2-S[0]*(S[0]-1)-S[1]*(S[1]-1)
    def ch(x,z):
        if z<0: return None
        return [p for p in range(S[side[x]]) if p%2==(z&1) and (p<S[side[x]]-5 if z>>1 else p>=5)]
    F=ch(0,f);G=ch(L-1,l)
    for p in F if F is not None else [None]:
        for q in G if G is not None else [None]:
            pin={v:t}
            if p is not None: pin[0]=p
            if q is not None: pin[L-1]=q
            if len({(side[x],r) for x,r in pin.items()})<len(pin): continue
            base=sum((deg[x]-2)*r for x,r in pin.items());A=[]
            for s in(0,1):
                fr=tuple(r for r in range(S[s]) if all(not(side[x]==s and r==rr) for x,rr in pin.items()))
                A.append(sums(fr,sum(side[x]==s and deg[x]==3 and x not in pin for x in range(n)),sum(side[x]==s and deg[x]==1 and x not in pin for x in range(n))))
            if any(C-base-a in A[1] for a in A[0]): return True
    return False
if __name__=='__main__':
    if sys.argv[1]=='sample':
        N,K=int(sys.argv[2]),int(sys.argv[3]);random.seed(int(sys.argv[4]));seen=set()
        while len(seen)<K:
            w='';left=N;pr=random.choice((.2,.4,.6))
            while left:
                if left>=2 and random.random()<pr: w+='1';left-=2
                else: w+='0';left-=1
            w=min(w,w[::-1])
            if not cls(w): seen.add(w)
        for w in seen:
            for v in range(N): print(w,v)
    else:
        c=collections.Counter();by=collections.defaultdict(collections.Counter)
        for x in sys.stdin:
            q=x.split()
            if q[0]!='BAD':
                print(x.strip());continue
            w=q[1];ok=possible(w,*map(int,q[2:6]));k=(q[6],'exact sum possible' if ok else 'excluded by the exact sum');c[k]+=1;by[w.count('1')][k]+=1
        print(dict(c))
        for k in sorted(by): print('leaves on the spine:',k,dict(by[k]))
