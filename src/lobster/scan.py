# best rank of clean sets over all lines with a gap under every arc, for many words.  scan.py K_LETTERS LO HI MAXSET S T MAXNODES SECONDS_NODES
import sys,itertools,subprocess,re
from multiprocessing.pool import ThreadPool
k,lo,hi,ms,S,T,mx,lim=map(int,sys.argv[1:9])
W=[w for w in itertools.product(range(lo,hi+1),repeat=2*k) if 2*k+sum(w)<=mx and (S!=T or tuple(x for i in range(k)[::-1] for x in w[2*i:2*i+2])>=w)]
def f(w):
    o=subprocess.run(['out/enum','r',str(ms),str(lim),str(S),str(T),*map(str,w)],capture_output=True,text=True).stdout
    return w,o
from collections import Counter
H=Counter();none=[];st=0;best={}
for w,o in ThreadPool(4).imap_unordered(f,W):
    r=[int(a) for a in re.findall(r' (\d+):\d+',o.split('ranks:')[1].split('\n')[0])]
    st+='stopped' in o
    if not r: none.append(w);continue
    H[max(r)]+=1
    if max(r) not in best: best[max(r)]=(w,o.split('best:')[1].strip()[:300])
print(f"words {len(W)} stopped {st} without a line {len(none)} best rank -> words {dict(sorted(H.items()))}")
for r in sorted(best)[-2:]: print(r,*best[r])
print('none e.g.',sorted(none,key=sum)[:8])
