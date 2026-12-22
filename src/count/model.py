import sys; import numpy as np; from an import *
n=int(sys.argv[1]); X=[];Y=[];tot={};
for r in load(n):
    if r['dep']==0 or r['dv']<3: continue
    s=r['I']/r['L']/r['orb']; a=tot.setdefault(r['t'],[0,r['L'],r['S'],r['dv']]); a[0]+=r['I']
    if r['big'] and s>0: X.append([1,r['lv'],r['deg']-1-r['lv'],r['dep']==1,r['dep'],np.log(r['L'])]); Y.append(np.log(s))
X=np.array(X,float);Y=np.array(Y); w,_,_,_=np.linalg.lstsq(X,Y,rcond=None); e=Y-X@w
big=[a for a in tot.values()]
print(n,'v largest: factor per leaf on p %.2f, per other child %.2f, on v %.2f, per depth %.2f, per e-fold of L %.2f; explained %.2f, typical miss factor %.2f'%(*np.exp(w[1:]),1-e.var()/Y.var(),np.exp(e.std())),
 '| deg v>=3: inserts not at v per line, mean over trees %.2f, least %.2f; sorted gaps per line %.2f'%(np.mean([a[0]/a[1] for a in big]),min(a[0]/a[1] for a in big),np.mean([a[2]/a[1] for a in big])),'| mean of i_p * (n-1): %.2f'%(np.exp(Y).mean()*(n-1)))
