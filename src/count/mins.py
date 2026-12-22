# min I_p by n, all p, deg v fixed / no spare leaf; python3 mins.py n
import sys; from an import *
n=int(sys.argv[1]); rs=[r for r in load(n) if r['dep']>0]
def spare(r): return vleaf(r['p'])-(1 if (r['br']==1 and r['dep']==1) else 0)
for name,f in (('v largest, no spare',lambda r:r['big'] and r['deg']+1<=r['dv'] and spare(r)==0),('dv=4 any',lambda r:r['dv']==4),('dv=4 no spare',lambda r:r['dv']==4 and spare(r)==0),('dv>=5 no spare',lambda r:r['dv']>=5 and spare(r)==0),('dv=3 no spare',lambda r:r['dv']==3 and spare(r)==0),('dv=3 one spare',lambda r:r['dv']==3 and spare(r)==1),('dv=4 one spare',lambda r:r['dv']==4 and spare(r)==1),('v largest, dv=3',lambda r:r['dv']==3 and r['big'] and r['deg']<3)):
    q=sorted((r for r in rs if f(r)),key=lambda r:r['I'])[:3]
    print(n,name,[(r['I'],r['p'],r['L']) for r in q], 'zeros',sum(f(r) and r['I']==0 for r in rs))
