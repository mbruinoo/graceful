# Stronger candidate: EVERY graceful labelling of a spider with the centre at 0 (not only the ones built leg by leg)
# accepts any leg strictly longer than all its legs.  Exhaustive over all such labellings, spiders up to N edges.
#   python3 longer_all.py N EXTRA      (tests lengths max+1 .. max+EXTRA, total capped at 17 labels)
import sys,itertools
N,EX=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x','3','0']
src=open('stuck.py').read().split("zig=tuple")[0]
def ins_for(Lx):
    g={}; exec(src.replace("L=int(sys.argv[1])","L=%d"%Lx),g); return g['inserts']
I={}
def labellings(shape):
    m=sum(shape); out=[]
    def rec(k,j,prev,used,ds,cur,legs):
        if k==len(shape): out.append(tuple(legs)); return
        for v in range(1,m+1):
            if v in used: continue
            d=abs(v-prev)
            if d in ds: continue
            if j==0 and k>0 and shape[k]==shape[k-1] and v<legs[k-1][0]: continue   # equal legs: order by first label
            c=cur+(v,)
            if j+1==shape[k]: rec(k+1,0,0,used|{v},ds|{d},(),legs+[c])
            else: rec(k,j+1,v,used|{v},ds|{d},c,legs)
    rec(0,0,0,frozenset(),frozenset(),(),[]); return out
import os; DIST=os.environ.get("DIST"); tot=bad=0
for k in (1,2,3,4,5):
    for s in itertools.combinations_with_replacement(range(1,N+1),k):
        if sum(s)>N or (DIST and len(set(s))<len(s)): continue
        labs=labellings(s); r=[]
        for L in range(max(s)+1,max(s)+EX+1):
            if sum(s)+L>16: break
            if L not in I: I[L]=ins_for(L)
            nb=sum(1 for f in labs if not I[L](f)); tot+=len(labs); bad+=nb; r.append((L,nb))
        print(s,len(labs),'labellings; (longer length, number refusing):',r,'  <-- REFUSED' if any(b for _,b in r) else '',flush=True)
print('total tests',tot,'refusals',bad)
if not DIST:
    s=(1,1,2,3); labs=labellings(s); bad=[f for f in labs if not I[4](f)]; print('refusing leg 4:',bad)
    for L in (1,2,3):
        if L not in I: I[L]=ins_for(L)
    lev=[((1,),)]
    for L in s[1:]: lev=set(g for f in lev for g in I[L](f))
    canon=lambda f: tuple(sorted(f))
    reach=set(canon(f) for f in lev); print('reachable (increasing order):',len(reach),'of',len(labs)); print('refuser reachable?',[canon(f) in reach for f in bad])
    for L in (5,6): print('refuser accepts',L,':',[bool(I.setdefault(L,ins_for(L))(f)) for f in bad])
