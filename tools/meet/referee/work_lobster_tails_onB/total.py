# adds the numbers of paste's outputs, line by line:  python3 total.py FILE...
import sys,re
from collections import Counter
T={};order=[]
for fn in sys.argv[1:]:
    for l in open(fn):
        if l.startswith('labellings'):
            k='labellings'; T.setdefault(k,[Counter(),Counter(),Counter(),[0,0,0]])
            nums=re.findall(r'\d+',l.split(';')[0]); 
            for i in range(3): T[k][3][i]+=int(re.findall(r'labellings (\d+), states (\d+) \(.* in (\d+)\)',l)[0][i])
            seg=[x for x in l.split(';') if ':' in x]
            for i,x in enumerate(seg): T[k][i].update({int(a):int(b) for a,b in re.findall(r' (\d+):(\d+)',x)})
            if 'without a state 0;' not in l: print('MARKED BLOCK WITHOUT STATE',fn)
        else:
            l=re.sub(r'(ends kept .*?\(item three only\) .*?of these good \d+);.*',r'\1',l).split('; first failure')[0].strip()
            pre=''
            if l.startswith('only item') and 'item five' not in l: pre,l=l.split(' differs: ',1); pre+=' differs: '
            k=pre+re.sub(r'\d+','#',l); T.setdefault(k,None)
            v=[int(x) for x in re.findall(r'\d+',l)]; T[k]=v if T[k] is None else [a+b for a,b in zip(T[k],v)]
for k,v in T.items():
    if k=='labellings': print('labellings, states, with a finished step inside:',v[3],'\nleast K at the marked t',dict(sorted(v[0].items())),'\nspare steps above 2K at t+8',dict(sorted(v[1].items())),'\nleast unfinished steps at t+8 (per part)',dict(sorted(v[2].items())))
    else:
        it=iter(v); print(re.sub('#',lambda m:str(next(it)),k))
