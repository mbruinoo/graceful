# survey.py: root positions of rooted skeletons (lead 1). One line per skeleton and piece count: positions found / asked.
# python3 survey.py  (about 15 minutes on 4 cores). Stretch order for bin: skeleton edges, then arms (root stretch = first arm).
import subprocess,random
from concurrent.futures import ThreadPoolExecutor
TAU=['0.02','0.1','0.2','0.3','0.4','0.5']
def lens(nst,seed,hi):
    r=random.Random(seed); return ','.join('%.2f'%(r.choice([1,1,2,hi,hi]) if hi>1 else 1) for _ in range(nst))
jobs=[]
for J,nst in [(1,3),(3,7),(7,15)]:
    shape='path' if J==1 else 'bin'
    for name,L in [('equal',','.join(['1']*nst)),('short root stretch',','.join('0.2' if i==J-1 else '1' for i in range(nst)))]+[('random %d, lengths 1..6'%s,lens(nst,100*J+s,6)) for s in range(4)]:
        for k in ([1,2,3] if J<7 else [3]):
            jobs.append((shape,J,k,name,L))
def run(j):
    shape,J,k,name,L=j
    tries,iters,lim=(20,800000,200) if J<7 else (6,6000000,600)
    try: o=subprocess.run(['./root',shape,str(J),str(k),str(tries),str(iters),'1',L]+TAU,capture_output=True,text=True,timeout=lim).stdout
    except subprocess.TimeoutExpired as e: o=(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else (e.stdout or '')
    y=o.count(' yes');n=o.count(' NO')
    return 'J=%d pieces=%d %-28s found %d, not found %d, not reached %d   lengths %s'%(J,k,name,y,n,len(TAU)-y-n,L)
with ThreadPoolExecutor(4) as ex:
    for l in ex.map(run,jobs): print(l,flush=True)
