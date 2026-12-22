# four or more letters: best rank by word, extras over the all-ones word.  scan4.py LETTERS EXTRA S T MAXSET SECONDS
import itertools,subprocess,re,sys,random,time
from multiprocessing.pool import ThreadPool
from collections import Counter
k,ex,S,T,ms,sec=map(int,sys.argv[1:7]); t0=time.time()
W=[]
for c in itertools.combinations_with_replacement(range(2*k),ex):
    w=[1]*(2*k)
    for i in c:w[i]+=1
    W.append(tuple(w))
random.seed(1);random.shuffle(W)
def f(w):
    if time.time()-t0>sec:return w,None
    return w,subprocess.run(['out/enum','r',str(ms),'40000000',str(S),str(T),*map(str,w)],capture_output=True,text=True).stdout
H=Counter();E={};no=st=done=0
for w,o in ThreadPool(4).imap_unordered(f,W):
    if o is None:continue
    done+=1;st+='stopped' in o;r=[int(x) for x in re.findall(r' (\d+):',o.split('ranks:')[1].split('\n')[0])]
    if not r:no+=1;continue
    H[max(r)]+=1;E.setdefault(max(r),(w,o.split('best:')[1].strip()[:700]))
print(f's{S} t{T} extra {ex}: done {done}/{len(W)} stopped {st} no line {no} best',dict(sorted(H.items())));m=max(E);print('  ',m,*E[m])
