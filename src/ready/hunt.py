# hunt.py FILE SMIN SMAX SEC ROUNDS PER : for skeletons not yet covered take the smallest uncovered leaf numbers (at most PER, one for each parity pattern first), search, append to FILE.g, repeat
import sys,subprocess,itertools,numpy as np,time,os
sys.path.insert(0,'src/ready'); from cover import *; from hunt_add import add
f,smin,smax,sec,rounds,per=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
g=f+'.g'; open(g,'a').close(); T0=time.time(); TL=float(os.environ.get('TL','100'))
def put(code,mn,free,q):
    v=list(mn)
    for i,x in zip(free,q): v[i]=x
    out='';k=0
    for c in code:
        out+=c
        if c in '([': out+=str(v[k]);k+=1
    return out
S=load(f,smax)
for l in open(g):
    c=l.split(' |')[0]
    if c.count('(')+c.count('[')<=smax: add(S,c)
todo=[c for c in S if smin<=len(c)//2<=smax]; done=set()
for r in range(rounds):
    ask=[];left=0;pts=0;big=0
    for code in sorted(todo,key=lambda c:(len(c),c)):
        if code in done: continue
        free,mn,top,G=run(S,code); bad=np.argwhere(~G) if G.ndim else ([] if G else np.zeros((1,0),int))
        if len(bad)==0: done.add(code); continue
        left+=1;pts+=len(bad); b=sorted((tuple(int(x)+mn[i] for x,i in zip(q,free)) for q in bad),key=lambda q:(sum(q),q)); seen=set();pick=[]
        for q in b:
            k=tuple(x%2 for x in q)
            if k not in seen: seen.add(k);pick.append(q)
        for q in b:
            if q not in pick: pick.append(q)
        big=max(big,sum(b[0]));ask+=[put(code,mn,free,q) for q in pick[:per]]
    print('round',r,'open skeletons',left,'uncovered points',pts,'largest least point',big,'asked',len(ask),'time %.0f'%(time.time()-T0),flush=True)
    if not ask or time.time()-T0>TL: break
    o=subprocess.run(['src/ready/out/gline',str(sec),str(int(time.time())%100000)],input='\n'.join(ask),capture_output=True,text=True).stdout
    open(g,'a').write(o)
    for l in o.splitlines(): add(S,l.split(' |')[0])
for s in range(smin,smax+1):
    a=[c for c in todo if len(c)//2==s]; print('skeleton nodes',s,':',len(a),'settled',sum(c in done for c in a),'open',[c for c in a if c not in done][:8])
