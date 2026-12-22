#!/usr/bin/env python3
"""supply.py N COUNT [thin=q] [tries=k] [max=m] [off] : the builder of src/e2e + src/two on the same random trees, with one addition:
a branch (at most m nodes) for which the rules know no slot (thin=0), or at most the share q of its slots, is given to the search one.cpp.
A slot found is kept with its line; nothing in src/e2e or src/two is edited.  Every built tree is checked from the definition there (assert) ."""
import sys,os,json,random,time,subprocess
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../two',D+'/../e2e'];os.chdir(D+'/../e2e')
import slots,census,lasttwo
from models import gen,KINDS
from concurrent.futures import ProcessPoolExecutor
a=sys.argv;opt=lambda k,d:float(next((x[len(k)+1:] for x in a if x.startswith(k+'=')),d))
THIN,TRIES,MAX=opt('thin',0),int(opt('tries',300)),int(opt('max',60));LOG=[];MEMO={}
lasttwo.install();Base=slots.Slots
def ask(T,b):
    N=[b]
    for u in N: N+=T.ch[u]
    ix={u:i for i,u in enumerate(N)};n=len(N);par=[ix[T.par[u]] for u in N[1:]];k=tuple(par)
    if k not in MEMO:
        f=sum(T.col[u]==T.col[b] for u in N);q=''.join('x %d %d %s\n'%(n,t,' '.join(map(str,par))) for t in range((f+1)//2))
        o=subprocess.run([D+'/out/one','3000',str(TRIES)],input=q,capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS='1')).stdout
        MEMO[k]=[(int(z[1]),list(map(int,z[3:]))) for z in map(str.split,o.splitlines()) if z[2]=='1']
    r=[]
    for t,p in MEMO[k]:
        A=[u for _,u in sorted((p[i],u) for i,u in enumerate(N) if T.col[u]==T.col[b])];B=[u for _,u in sorted((p[i],u) for i,u in enumerate(N) if T.col[u]!=T.col[b])]
        assert A[t]==b;r.append((t,A,B))
    return r
class Supply(Base):
    def branch(s,b,ch,wide=True):
        x=super().branch(b,ch,wide);T=s.T
        if b==T.v or len(ch)!=len(T.ch[b]) or not 12<T.size[b]<=MAX or bin(x[0]).count('1')>THIN*s.F[b]: return x
        key=s.key(b,ch);z=ask(T,b);LOG.append((T.size[b],bin(x[0]).count('1'),len(z)))
        for t,A,B in z: s.add(key,t,('found',A,B),s.F[b],T.size[b])
        return s.get(b,ch)
    def line(s,b,kids,t):
        r=s.rec['S',s.key(b,kids),t]
        return (list(r[1]),list(r[2])) if r[0]=='found' else super().line(b,kids,t)
if 'off' not in a: slots.Slots=Supply
census.METHOD='all3';census.St.usetail=True;census.St.grant='';census.St.usepairs=True
def job(x):
    LOG.clear();d=census.job(x);d['ask']=list(LOG);d['seed']=x[7];return d
if __name__=='__main__':
    n,cnt=int(a[1]),int(a[2]);J=[]
    for k in KINDS:
        r=random.Random(k+str(n))
        for i in range(cnt): A,v=gen(k,n,r);J.append((k,None,A,v,150,12,False,i,4))
    random.Random(1).shuffle(J);t0=time.time()
    with ProcessPoolExecutor(4) as ex: Z=list(ex.map(job,J,chunksize=1))
    print('n',n,'trees per kind',cnt,'thin',THIN,'tries',TRIES,'max',MAX,'OFF' if 'off' in a else '','%.0fs'%(time.time()-t0));census.report(Z)
    q=[y for d in Z for y in d['ask']];print('searches',len(q),'of which gave a slot',sum(y[2]>0 for y in q),'| on branches with no known slot',sum(y[1]==0 for y in q),'gave',sum(y[1]==0 and y[2]>0 for y in q))
    json.dump(Z,open(D+'/out/supply_%d_%g_%s.json'%(n,THIN,'off' if 'off' in a else 'on'),'w'))
