# check_hang.py : tests the hand rule from the definition only.  (1) every block a, b, t in range; (2) whole trees: random H with a throat line, v on 0, q at depth 0 or 1.
import random,sys; from hang import block,hang
def graceful(E,slot): n=len(slot); return sorted(slot.values())==list(range(n)) and sorted(abs(slot[u]-slot[w]) for u,w in E)==list(range(1,n)) and len(E)==n-1
bad=done=miss=0; need={}
for t in (0,1):
    for b in range(0,31):
        for a in range(0,160):
            if a+b==0: continue
            B=block(a,b,t)
            if B is None: need[t,b]=a+1; miss+=1; continue
            M=2*a+3*b; done+=1
            bad+= sorted(map(len,B))!=[2]*a+[3]*b or sorted(v for l in B for v in l)!=list(range(t+1,t+M+1)) or sorted(x for l in B for x in [l[0]]+[abs(p-q) for p,q in zip(l,l[1:])])!=list(range(1,M+1))
print('blocks',done,'wrong',bad); print('least a for b = 0..30:',{t:[need.get((t,b),0) for b in range(31)] for t in (0,1)}); print('a >= 7b/2+22 always enough:',all(v<=3.5*b+22 for (t,b),v in need.items()))
random.seed(5); bad=cnt=big=0
while cnt<4000:                                               # random throat line: every length L from n-1 down joins a low slot to a high one, tree
    n=random.randint(3,60); lo=random.randint(1,n-1); par=list(range(n))
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    E=[]
    for L in range(n-1,0,-1):
        c=[i for i in range(max(0,lo-L),min(lo,n-L)) if f(i)!=f(i+L)]
        if not c: break
        i=random.choice(c); par[f(i)]=f(i+L); E.append((i,i+L))
    if len(E)<n-1: continue
    t=random.randint(0,1); q=random.choice([lo-1-t,lo+t])
    if not 0<=q<n: continue
    b=random.randint(0,8); a=random.randint(1,120); B=block(a,b,t)
    if B is None: continue
    E2,s2=hang(E,{u:u for u in range(n)},q,B,t); cnt+=1; bad+=not graceful(E2,s2) or (s2[0]!=0); big=max(big,len(s2))
print('whole trees',cnt,'up to',big,'nodes, wrong',bad)
