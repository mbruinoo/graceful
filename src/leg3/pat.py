# where do the k new nodes go?  python3 pat.py n k   (all lines on n nodes, v on 0 of degree >= 3, every q; readiness ignored)
import sys; from itertools import permutations; from collections import Counter
n,k=int(sys.argv[1]),int(sys.argv[2]); N=n-1; M=N+k
L=[]
def rec(l,u,e):
    if not l: L.append(list(e)); return
    for i in range(N-l+1):
        a,b=u[i],u[i+l]
        if a!=b: e.append((i,i+l)); rec(l-1,[b if z==a else z for z in u],e); e.pop()
rec(N,list(range(n)),[])
import random; random.seed(1); L=[e for e in L if sum(a==0 for a,b in e)>=3]; tot=len(L); L=random.sample(L,min(tot,1500))
pre=[]
for q in permutations(range(1,M+1),k):
    s=[abs(q[i]-q[i+1]) for i in range(k-1)]
    if len(set(s))==k-1:
        t=set(q); pre.append((q,s,[z for z in range(M+1) if z not in t]))
C=Counter();D=Counter();F=Counter();ok=0;ex={}
for e in L:
    good=set()
    for q,s,pos in pre:
        us=set(s)
        for a,b in e:
            l=pos[b]-pos[a]
            if l in us: break
            us.add(l)
        else:
            miss=[l for l in range(1,M+1) if l not in us][0]
            for x in (q[0]-miss,q[0]+miss):
                if 0<=x<=M and x not in q:
                    i=pos.index(x); good.add(i)
                    gaps=sorted(sum(p<z for p in pos) for z in q)      # gap g = between old slots g-1 and g
                    cr=[sum(a<g<=b for a,b in e) for g in gaps]; so=[]
                    for g,c in zip(gaps,cr): so.append('S' if all((a<g<=b)==(b-a>N-c) for a,b in e) else 'u')
                    big=sorted([miss]+s,reverse=True)
                    shape='one gap' if len(set(gaps))==1 else 'two gaps' if len(set(gaps))==2 else 'three gaps'
                    C[shape]+=1; D[(shape,''.join(so))]+=1; F[(shape,sum(g==n for g in gaps),sum(g==1 for g in gaps),'q=v' if i==0 else 'q')]+=1
                    ex.setdefault((shape,''.join(so)),[]).append((e,i,q,[miss]+s))
    ok+=len(good)
print('lines',tot,'sample',len(L),'share of (line,q) that work %.2f'%(ok/len(L)/n)); print(C)
for k_,c in D.most_common(14): print(c,k_)
print('(shape, on top, in gap 1, q)'); 
for k_,c in F.most_common(14): print(c,k_)
for k_ in list(ex)[:8]:
    e,i,q,s=random.choice(ex[k_]); print(k_,'line',' '.join('%d-%d'%b for b in e),'q on',i,'-> new slots',q,'lengths',s)
