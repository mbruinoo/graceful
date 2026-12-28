import sys
from common import *
bad=0; cnt=0; cache={}
kept=open('rows012.txt','w'); L=set('012abcde')
for line in open('rows.txt'):
    f=line.split(); cnt+=1
    if f[0]=='B': p,w,q,one=int(f[1]),f[2],int(f[3]),f[4]; num=list(map(int,f[5:])); cap=False
    else:
        assert f[0]=='T' and f[1]=='S'; w,q,one=f[2],int(f[3]),f[4]; num=list(map(int,f[5:])); cap=True
    key=(w,cap)
    t=cache.get(key)
    if t is None:
        t=build(w,cap)
        if len(w)<8: cache[key]=t
    n,E,first,last=t
    r = alpha_ok(n,E,num) if len(num)==n else None
    ok = r is not None and one=='1'
    if ok:
        col,sz=r
        ok = sz[col[last]]-1-num[last]==q and (cap or num[first]==p)
    if not ok:
        bad+=1
        if bad<5: print("BAD",line[:200])
    elif set(w)<=L:
        if cap: kept.write("T %s %d %d\n"%(w,q,num[0]))
        else: kept.write("B %s %d %d\n"%(w,p,q))
print(cnt,"rows",bad,"bad")
