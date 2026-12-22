# hubslot.py K SHAPE... : all ready lines at the hub (A = K leaves, [] = y): on which slot the hub stands, and some of the lines
import sys,subprocess; from yex import tp; from collections import Counter
from concurrent.futures import ThreadPoolExecutor
def job(a):
    sh,k=a; t=sh.replace('A','()'*k); N=len(t)//2-1
    try: o=subprocess.run(['../count/out/hub'],input=tp(t),capture_output=True,text=True,env={'SHOW':'1','LIM':'100000000'},timeout=25).stdout.split('\n')
    except subprocess.TimeoutExpired: return sh,k,N,'?',{}, []
    L=[l.split() for l in o if l.startswith('  y')]; H=Counter()
    for l in L:
        y,d=int(l[1]),int(l[3]); S={int(e.split('-')[1]) for e in l[6:]}; H[min(((p for p in (y-d,y+d) if p in S)),key=lambda p:min(p,N-p),default=None)]+=1
    return sh,k,N,o[-2].split()[1],dict(H.most_common(8)),[' '.join(l) for l in L]
if __name__=='__main__':
    K=int(sys.argv[1])
    with ThreadPoolExecutor(3) as E:
        for sh,k,N,c,H,L in E.map(job,[(s,k) for s in sys.argv[2:] for k in (K,K+1)]):
            print(sh,'k',k,'N',N,'ready',c,'hub on:',H)
            if k==K: 
                for l in L[::max(1,len(L)//4)][:4]: print('    ',l)
