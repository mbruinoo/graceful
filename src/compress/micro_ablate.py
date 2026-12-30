"""python3 micro_ablate.py DIR : why does seeing the unbuilt part hurt? DIR has d_SEED_SIZE.txt (from ./micro data), t13.txt t16.txt t20.txt, ./micro_ties.
14-weight models trained on sizes 8-12 mixed, one seed per data set, 5 seeds; played with random ties, 30 tries a tree."""
import sys,subprocess,numpy as np
from micro_train import load,fit
D=sys.argv[1]; import itertools
NM={3:'neighbours',4:'leaf',5:'below',8:'central',12:'open at parent'}
V={'+'.join(NM[i] for i in c) or 'none':[i for i in NM if i not in c] for r in range(6) for c in itertools.combinations(NM,r)}  # name = facts given
res={k:[] for k in V}
for seed in range(1,6):
    L=[load(f'{D}/d_{seed}_{n}.txt') for n in (8,9,10,11,12)]; m=max(x[0].shape[1] for x in L)
    pad=lambda a:np.pad(a,((0,0),(0,m-a.shape[1]))+((0,0),)*(a.ndim-2))
    X,W,K=[np.concatenate([pad(x[i]) for x in L]) for i in range(3)]; p=np.random.default_rng(seed).permutation(len(X)); X,W,K=X[p],W[p],K[p]
    for k,drop in V.items():
        Y=X.copy(); Y[:,:,drop]=0; w,(l,_,a)=fit(Y,W,K,0,seed); w[drop]=0; f=f'{D}/net.txt'; open(f,'w').write('0 '+' '.join('%.5f'%x for x in w))
        row=[a]+[float(subprocess.run([f'{D}/micro_ties',f'{D}/t{n}.txt',f,'30'],capture_output=True,text=True).stdout.split()[1]) for n in (13,16,20)]; res[k].append(row)
    print('seed',seed,'done',file=sys.stderr,flush=True)
print('| facts given | finishable move picked | one try, 13 nodes | 16 | 20 |\n|---|---|---|---|---|')
for k,r in res.items():
    a=np.array(r); print('| %s | %s |'%(k,' | '.join('%.3f ± %.3f'%(m,s) for m,s in zip(a.mean(0),a.std(0)))))
