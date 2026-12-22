import sys
from collections import defaultdict
def load(n):
    for l in open('out/r%d'%n):
        t=l.split(); yield dict(t=t[0],n=int(t[1]),dv=int(t[2]),big=int(t[3]),L=int(t[4]),S=int(t[5]),p=t[6],dep=int(t[7]),deg=int(t[8]),br=int(t[9]),lv=int(t[10]),orb=int(t[11]),R=int(t[12]),I=int(t[13]))
def vleaf(t): # number of leaf children of v
    d=0;c=0
    for i,x in enumerate(t):
        if x in '([': d+=1; c+= d==2 and t[i+1] in ')]'
        else: d-=1
    return c
if __name__=='__main__':
    ns=range(5,int(sys.argv[1])+1)
    Z=defaultdict(list)
    for n in ns:
        rs=[r for r in load(n) if r['dep']>0]
        z=defaultdict(int);tot=defaultdict(int)
        for r in rs:
            tot[min(r['dv'],5)]+=1
            if r['I']==0: z[min(r['dv'],5)]+=1; Z[r['dv'],r['big']].append((n,r['p'],r['L']))
        print(n,'zero/total by deg v (5=5+):',{k:(z[k],tot[k]) for k in sorted(tot)})
        big=[r for r in rs if r['big'] and r['deg']+1<=r['dv']]
        if not big: continue
        m=lambda q:'%.3f I=%d R=%d L=%d %s'%(q['R']/q['L'],q['I'],q['R'],q['L'],q['p'])
        for a in sorted(big,key=lambda r:r['R']/r['L'])[:4]: print('   share',m(a))
        nz=[r for r in big if vleaf(r['p'])==0 or (vleaf(r['p'])==1 and r['br']==1 and r['dep']==1)]
        for a in sorted(big,key=lambda r:r['I'])[:2]: print('   count',m(a))
        for a in sorted(nz,key=lambda r:r['I'])[:4]: print('   count, no spare leaf on v',m(a))
    for k in sorted(Z): 
        if k[0]>=2: print(k,len(Z[k]),Z[k][:6] if k[0]<3 else Z[k][:20])
