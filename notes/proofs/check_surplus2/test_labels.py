"""Reads LAB lines of `DUMP=1 bin/follow build ...` and tests each labelling from the definition of a graceful labelling.
The tree is rebuilt from the word; one side gets 0, 1, ... by place, the other n-1, n-2, ... by place; the edge lengths must be 1, ..., n-1.
Control: the same labelling with two places of one side exchanged must (nearly always) fail."""
import sys
ok=bad=ctl=0; lo=10**9; hi=0; sizes=set()
def graceful(w,sp,lp):
    lab={}; side={}; edges=[]; it=iter(lp)
    for i,ch in enumerate(w,1):
        lab['s',i]=sp[i-1]; side['s',i]=i%2
        if i>1: edges.append((('s',i-1),('s',i)))
        if ch=='1': lab['l',i]=next(it); side['l',i]=1-i%2; edges.append((('s',i),('l',i)))
    n=len(lab); f={x:(p if side[x] else n-1-p) for x,p in lab.items()}
    small=[x for x in lab if side[x]]                       # alpha: the numbers on one side are all below those on the other
    return n,sorted(f.values())==list(range(n)) and sorted(abs(f[a]-f[b]) for a,b in edges)==list(range(1,n)) and max(f[x] for x in small)==len(small)-1
for l in sys.stdin:
    if not l.startswith('LAB'): continue
    h,s,t=l[4:].split('|'); w,st,leaf,pl=h.split(); sp=list(map(int,s.split())); lp=list(map(int,t.split())); st=int(st)
    v=lp[w[:st].count('1')-1] if leaf=='1' else sp[st-1]
    n,g=graceful(w,sp,lp); ok+=g and v==int(pl); bad+=not(g and v==int(pl)); sizes.add(n)
    sp[2],sp[6]=sp[6],sp[2]; ctl+=not graceful(w,sp,lp)[1]
print(f"{ok} labellings right, {bad} wrong, {min(sizes)} to {max(sizes)} nodes, {len(sizes)} sizes; control: {ctl} of {ok+bad} spoiled ones rejected")
