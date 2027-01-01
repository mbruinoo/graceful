#!/usr/bin/env python3
"""python3 coarse.py BUILDER OUT.csv : the coarse grid of REPORT.md. For each kind and n, climb the ladder of reserve
sizes k (edges) until 9 of 10 trees finish. A cell has a time cap; trees not reached count as not finished (n_tried
says how many were tried). 3 processes."""
import subprocess, sys, os, time
from concurrent.futures import ThreadPoolExecutor
B,OUT=sys.argv[1],sys.argv[2]
KINDS=['random','deg3','binary','comb','legs2','legs3','sqrtlegs','path','spider3leg','broom','hubs']
NS=[50,100,200,400,1000]
LADDER=[6,10,16,24,36,56,80,120,180,270]
CAP={50:40,100:50,200:60,400:75,1000:90}
old={}
if os.path.exists(OUT):
    for l in open(OUT).read().split()[1:]:
        w=l.split(','); old[(w[0],int(w[1]),int(w[2]))]=tuple(map(int,w[3:6]))
out=open(OUT,'a')
if not old: out.write('kind,n,k,n_tried,holding,finished,seconds_capped\n')
T0=time.time(); left=[]
def cell(kind,n,k):
    if (kind,n,k) in old: return old[(kind,n,k)]
    if time.time()-T0>400: left.append(1); return None
    try:
        t=subprocess.run([B,kind,str(n),str(k),'10'],capture_output=True,text=True,timeout=CAP[n],env={'PROG':'1'}).stdout; capped=0
    except subprocess.TimeoutExpired as e:
        t=(e.stdout or b'').decode(); capped=1
    rows=[l.split() for l in t.splitlines() if l.startswith('TREE')]
    r=(len(rows),sum(int(x[2]) for x in rows),sum(int(x[3]) for x in rows))
    out.write(f'{kind},{n},{k},{r[0]},{r[1]},{r[2]},{capped}\n'); out.flush()
    return r
def job(a):
    n,kind=a; bad=0
    for k in LADDER:
        if k>0.6*n: break
        c=cell(kind,n,k)
        if c is None: break
        tried,hold,fin=c
        if fin>=9: break
        if tried and hold==0: bad+=1
        if bad==2: break
with ThreadPoolExecutor(3) as ex: list(ex.map(job,[(n,kind) for n in NS for kind in KINDS]))
print('complete' if not left else 'again')
