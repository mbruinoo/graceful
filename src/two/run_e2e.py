#!/usr/bin/env python3
"""run_e2e.py : the final builder of src/e2e (census.py, method all3) on the same random trees, with and without the last two at once.
  run_e2e.py N COUNT [two] [tl=4] [R=150]"""
import sys,os,json,random,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../e2e');sys.path.insert(0,D)
os.chdir(D+'/../e2e')
import census,lasttwo
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from models import gen,KINDS
a=sys.argv;two='two' in a;tl=float(next((x[3:] for x in a if x.startswith('tl=')),4));R=int(next((x[2:] for x in a if x.startswith('R=')),150))
if two: lasttwo.install()
census.METHOD='all3';census.St.usetail=True;census.St.grant='';census.St.usepairs=True
def why2(z):
    c,info=census.why(z)
    return c,info
def job(x):
    b=sum(lasttwo.STATS.values());d=census.job(x);d['two']=sum(lasttwo.STATS.values())-b
    if d['r']!='ok' and 'info' in d and d['cls']=='v, no order fits': d['cls']=refine(d)
    return d
def refine(d):
    """after the last two at once: does counting still forbid it?  sizes (m, F) of the branches of v"""
    import itertools
    br=[(m,F) for m,_,F in d['info']['branches']];n=len(br)
    for i in range(n):
        for j in range(i):
            Rr=[br[k] for k in range(n) if k not in(i,j)]
            for o in itertools.permutations(Rr[:7]):
                t=0;g=True
                for m,F in o: g=g and t<F;t+=m-F
                if g and t<=br[i][0]+br[j][0]-2: return 'v, two at once allowed by counting, not found'
    return 'v, no order fits even two at once'
if __name__=='__main__':
    n,cnt=int(a[1]),int(a[2]);J=[]
    for k in KINDS:
        r=random.Random(k+str(n))
        for i in range(cnt): A,v=gen(k,n,r);J.append((k,None,A,v,R,12,False,i,tl))
    random.Random(1).shuffle(J);t0=time.time()
    with ProcessPoolExecutor(4) as ex: Dd=list(ex.map(job,J,chunksize=1))
    print('n',n,'trees per kind',cnt,'last two at once' if two else 'as it stood','%.0fs'%(time.time()-t0))
    census.report(Dd);print('built trees that used the last two at once:',sum(1 for d in Dd if d['r']=='ok' and d.get('two')))
    os.makedirs(D+'/out',exist_ok=True);json.dump(Dd,open(D+'/out/e2e_%d_%s.json'%(n,'two' if two else 'base'),'w'))
