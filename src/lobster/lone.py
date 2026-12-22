# caterpillar with one leg of 2: for which leaf numbers is there a line with a gap under every arc?  exact
import itertools,subprocess,re,sys
from multiprocessing.pool import ThreadPool
arms=[int(a) for a in sys.argv[1].split(',')]; hi=int(sys.argv[2]); s,t=sys.argv[3:5]; lo=int(sys.argv[5]) if len(sys.argv)>5 else 1
W=list(itertools.product(range(lo,hi+1),repeat=len(arms)))
def f(w):
    a=[str(x) for k,l in zip(w,arms) for x in (k,l)]
    o=subprocess.run(['out/enum','r','3','20000000',s,t,*a],capture_output=True,text=True).stdout
    return w,int(re.search(r'lines=(\d+)',o)[1]),'stopped' in o,o
R=ThreadPool(4).map(f,W)
no=[w for w,c,st,_ in R if not c and not st]
print(arms,'s,t',s,t,'words',len(R),'none',len(no),'stopped',sum(r[2] for r in R),'e.g. none',no[:10],'max-count',max(r[1] for r in R))
from collections import Counter
H=Counter()
for w,c,st,o in R:
    r=[int(x) for x in re.findall(r' (\d+):',o.split('ranks:')[1].split('\n')[0])]
    H[max(r) if r else -1]+=1
print('   best rank of clean sets:',dict(sorted(H.items())))
