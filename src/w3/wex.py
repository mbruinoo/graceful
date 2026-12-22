# wex.py [SEC] < TREES: exact W3 for trees with few inner nodes: ../count/hub.cpp for every kind of parent of a leaf not on v.  4 at a time.
# prints tree, YES or ZERO or ? ; with ALL=1 in the environment the full counts.  Time limit SEC (default 40) in all.
import sys,subprocess,os,time; sys.path.insert(0,'../count'); from mono import parse,enc,nodes
from concurrent.futures import ThreadPoolExecutor
A=os.getenv('ALLC'); T0=time.time(); sec=float(sys.argv[1]) if len(sys.argv)>1 else 40
def job(t):
    x=parse(t); m={}
    for q,_,d in list(nodes(x)):
        i=[j for j,c in enumerate(q[1]) if not c[1]]
        if d and i: y=q[1].pop(i[0]); q[0]=True; m[enc(x)]=len(i); q[0]=False; q[1].insert(i[0],y)
    r=[]
    for c in sorted(m,key=lambda c:-m[c]):
        left=sec-(time.time()-T0)
        if left<=0: r.append('?'); break
        try: o=subprocess.run(['../count/out/hub'],input=c,capture_output=True,text=True,timeout=left,env=({} if A else {'CAP':'1'})).stdout.split()[1]
        except subprocess.TimeoutExpired: o='?'
        r.append((m[c],o) if A else o)
        if not A and o=='1+': return t,'YES',r
    if A: return t,('ZERO' if all(o=='0' for _,o in r) else 'count'),r
    return t,('?' if '?' in r else 'ZERO'),r
with ThreadPoolExecutor(4) as E:
    for t,a,r in E.map(job,sys.stdin.read().split()): print(t,len(t)//2,a,*(r if A or a!='YES' else []),flush=True)
