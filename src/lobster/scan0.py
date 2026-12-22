# s = t = 0, three letters, K1 = K3 = 0: rank over L1 K2 L2 L3 (4 wanted).
import itertools,subprocess,re,sys
from multiprocessing.pool import ThreadPool
from collections import Counter
hi,mx,ms=map(int,sys.argv[1:4]); K13=sys.argv[4] if len(sys.argv)>4 else '0'
W=[w for w in itertools.product(range(1,hi+1),repeat=4) if 6+sum(w)<=mx and w[0]<=w[3]]
def f(w):
    a,k,b,c=w
    return w,subprocess.run(['out/enum','r',str(ms),'30000000','0','0',K13,str(a),str(k),str(b),K13,str(c)],capture_output=True,text=True).stdout
H=Counter();ex={};no=[];st=0
for w,o in ThreadPool(4).imap_unordered(f,W):
    st+='stopped' in o; r=[int(x) for x in re.findall(r' (\d+):',o.split('ranks:')[1].split('\n')[0])]
    if not r:no.append(w);continue
    H[max(r)]+=1; ex.setdefault(max(r),(w,o.split('best:')[1].strip()[:400]))
print(len(W),'words, stopped',st,'no line',len(no),sorted(no,key=sum)[:12],dict(H)); m=max(ex);print(m,ex[m])
