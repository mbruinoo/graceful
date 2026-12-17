# Independent re-check (main session) of the helper's block rule: inserting a graceful block of b vertices
# at gap g with one connector is graceful  <=>  non-crossing lengths are {b,2b,..,kb} and connector = (k+1)b.
import itertools,sys
def graceful(m):
    out=[]
    for pos in itertools.product(*[range(m+1-L) for L in range(1,m+1)]):
        par=list(range(m+1))
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        ok=True
        for i,p in enumerate(pos):
            a,b=f(p),f(p+i+1)
            if a==b: ok=False;break
            par[a]=b
        if ok: out.append([(p,p+i+1) for i,p in enumerate(pos)])
    return out
G={m:graceful(m) for m in range(0,7)}
M=int(sys.argv[1]); cases=bad=0
for m in range(1,M+1):
  for E in G[m]:
    for b in range(1,4):
      for Q in G[b-1]:
        for g in range(0,m+2):
          sh=lambda x:x+b if x>=g else x
          E2=[(sh(u),sh(v)) for u,v in E]+[(g+u,g+v) for u,v in Q]
          non=sorted(v-u for u,v in E if not(u<g<=v))
          k=len(non); rule_ok = non==[b*(i+1) for i in range(k)]
          for old in range(m+1):
            for q in range(b):
              a,c=sh(old),g+q; l=abs(a-c)
              good=sorted([v-u for u,v in E2]+[l])==list(range(1,m+b+1))
              pred=rule_ok and l==(k+1)*b
              cases+=1; bad+= good!=pred
print('m<=%d cases %d mismatches %d'%(M,cases,bad))
