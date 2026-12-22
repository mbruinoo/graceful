# how does the share i_p = I/(L*orbit) behave?  python3 law.py n
import sys; from an import *; from math import log
n=int(sys.argv[1]); rs=[r for r in load(n) if r['dep']>0 and r['dv']>=3]
def tab(name,f,rs=rs):
    g=defaultdict(lambda:[0,0.,9.,0.])
    for r in rs:
        s=r['I']/r['L']/r['orb'];a=g[f(r)];a[0]+=1;a[1]+=s;a[2]=min(a[2],s);a[3]=max(a[3],s)
    print(n,name,{k:'%d: %.2f [%.2f,%.2f]'%(a[0],a[1]/a[0],a[2],a[3]) for k,a in sorted(g.items())[:9]})
tab('deg p',lambda r:r['deg']); tab('depth',lambda r:r['dep']); tab('branch',lambda r:r['br']); tab('leaves on p',lambda r:r['lv']); tab('deg v',lambda r:r['dv'])
tab('sum over p of i_p, floor(4x)/4',lambda r:0)
# total number of inserts per line, S = sorted inner gaps per line
T={}
for r in load(n):
    t=T.setdefault(r['t'],[r['dv'],r['L'],r['S'],0]); 
    if r['dep']>0: t[3]+=r['I']
for d in (1,2,3,4,5):
    q=[t for t in T.values() if (t[0]==d or d==5 and t[0]>5)]; 
    if q: print('  deg v',d,'trees',len(q),'sorted gaps per line %.2f'%(sum(t[2] for t in q)/sum(t[1] for t in q)),'inserts not at v per line %.2f, smallest %.2f'%(sum(t[3] for t in q)/sum(t[1] for t in q),min(t[3]/t[1] for t in q)))
