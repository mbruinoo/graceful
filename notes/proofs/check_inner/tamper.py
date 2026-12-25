"""Reader B, INNER: the verifier must refuse spoiled certificates. tamper.py FILE.gz : changes one thing at random, many times; also counts leaves without the verifier."""
import sys,gzip,json,random,copy,collections,time
from verify import Region,Q
g=random.Random(5); R=[json.loads(l) for l in gzip.open(sys.argv[1],'rt')]; big=[r for r in R if 20<len(r['tree'])<3000] or R
t=time.time(); n=sum(Region(r).check() for r in R); raw=sum(x[0]=='l' for r in R for x in r['tree']); hy=sum(len(x[1])+len(x[2]) for r in R for x in r['tree'] if x[0]=='l'); print('one process: %d leaves checked of %d in the file (%d rows in them), %.2f s'%(n,raw,hy,time.time()-t))
res=collections.Counter(); kinds=['drop hypothesis','drop failed','smaller multiplier','negative multiplier','bigger T row','drop branch','cut swapped','n smaller']
def visited(r):
    P=Region(r); P.check(); return P.seen      # branches of conditions that cannot fail are never opened
for it in range(400):
    r=copy.deepcopy(g.choice(big)); k=kinds[it%len(kinds)]; tr=r['tree']; vis=visited(r); T=[tr[i] for i in sorted(vis)]; L=[x for x in T if x[0]=='l' and x[1]]; x=g.choice(L)
    if k=='drop hypothesis': x[1].pop(g.randrange(len(x[1])))
    elif k=='drop failed': x[2].pop(g.randrange(len(x[2])))
    elif k=='smaller multiplier': h=g.choice(x[1]); h[-1]=str(Q(h[-1])*Q(1,2))
    elif k=='negative multiplier': h=g.choice(x[1]); h[-1]='-'+h[-1]
    elif k=='bigger T row': r['T']=r['T']//2
    elif k=='drop branch':
        o=g.choice([y for y in T if y[0]=='o']); V=[i for i,c in enumerate(o[2]) if c in vis]
        if len(V)<2: continue
        a,b=g.sample(V,2); o[2][a]=o[2][b]
    elif k=='cut swapped':
        p=[h for y in T if y[0]=='l' for h in y[1] if h[0]=='p' and h[1]!='v' and h[2]!='end']
        if not p: continue
        h=g.choice(p); h[1],h[2]=h[2],h[1]
    else: r['NMIN']=r['NMIN']//2
    try: Region(r).check(); res[k,'accepted']+=1
    except (AssertionError,KeyError,IndexError): res[k,'refused']+=1
for k in sorted(res): print(k,res[k])
