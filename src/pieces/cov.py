# cov.py FILE: coverage of each universal line of S (from omni) against features of the line
import sys,collections
rows=[]
for l in open(sys.argv[1]):
    p=l.split(); n=int(p[0]); E=[tuple(map(int,e.split('-'))) for e in p[4:]]; c,o=int(p[2]),int(p[3])
    A=collections.defaultdict(list)
    for a,b in E: A[a].append(b); A[b].append(a)
    lf=[y for y in range(1,n) if len(A[y])==1 and A[y][0]]; sp=[y for y in A[0] if len(A[y])==1]
    def alone(y): e=abs(A[y][0]-y); return all((a<y<b)==(b-a>e) for a,b in E if y not in (a,b))
    def ports(w):
        r=0
        for g in range(1,n+1):
            ov=[b-a for a,b in E if a<g<=b]; k=len(ov); D=n-k
            if k and min(ov)!=n-k: continue
            r+= (g-D==w)+(g+D-1==w)
        return r
    throat=any(all(a<g<=b for a,b in E) for g in range(1,n))
    pt=[ports(w) for w in lf]
    rows.append(dict(t=p[1],n=n,cov=c/o,throat=throat,alone=sum(map(alone,lf))==len(lf),farspare=(n-1) in sp,allports=min(pt,default=0)>0,minports=min(min(pt,default=0),3),nl=len(lf),line=' '.join(p[4:]),near=sum(pt)>=2*len(lf),
      leafnext=all(abs(A[y][0]-y)==1 for y in lf) if len(lf)==1 else None))
for n in (7,8,9):
    R=[r for r in rows if r['n']==n and r['nl']]; print(n,'lines',len(R),'mean coverage',round(sum(r['cov'] for r in R)/len(R),3))
    best={}
    for r in R: best[r['t']]=max(best.get(r['t'],0),r['cov'])
    for f in ('throat','alone','farspare','allports','minports','near'):
        g=collections.defaultdict(list)
        for r in R: g[r[f]].append(r)
        print('  ',f,{k:(len(v),round(sum(x['cov'] for x in v)/len(v),3), 'is best %.2f'%(sum(x['cov']==best[x['t']] for x in v)/len(v))) for k,v in sorted(g.items())})
for r in sorted(rows,key=lambda r:(r['n'],r['t'],-r['cov'])):
    if r['n']<=6 or (r['n']==7 and r['nl']==1): print(r['t'],round(r['cov'],2),r['line'],'throat' if r['throat'] else '','allports' if r['allports'] else '')
