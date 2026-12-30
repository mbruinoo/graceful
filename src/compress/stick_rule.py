# PYTHONPATH=. python3 ./stick_rule.py, run in the folder with the p_*.txt files (PYTHONPATH = this folder): the one-sentence test against the exact answers
import numpy as np
from stick_train import auc
for f in ['p_hold10','p_test11','p_test12','p_test14']:
    R=[]
    for line in open(f+'.txt'):
        a=list(map(int,line.split()));w,n,lm,nm,k=a[:5]
        lens=[l for l in range(1,n) if lm>>l&1];free={y for y in range(n) if nm>>y&1};wait={a[5+6*i] for i in range(k)}
        pairs={l:sum((y+l in free|wait)+(y-l in free|wait) for y in free)-sum(y+l in free for y in free) for l in lens}
        r1=all(pairs.values()); r2=all(any(abs(y-p) in lens for y in free) for p in wait)
        score=min(pairs.values()); top=pairs[max(lens)]
        R.append((w,r1,r2,score,top))
    R=np.array(R,float);y=R[:,0]
    for name,c in [('every length has a place',R[:,1]),('every waiting number has a move',R[:,2]),('both',R[:,1]*R[:,2])]:
        print(f,name,'| finishable passing %.4f'%c[y==1].mean(),'| unfinishable caught %.3f'%(1-c[y==0]).mean(),'| AUC %.3f'%auc(c,y))
    print(f,'AUC fewest places of any length %.3f'%auc(R[:,3],y),'places of the longest %.3f'%auc(R[:,4],y))
