# cover.py n.. : every legs-only (T, v), deg v >= 3, on n nodes with a node q, not v, that carries k >= 1 legs of 2 nodes.  Is there a j <= k such that
# H = T minus j of these legs has a line with v on 0, a throat, and q at depth t <= (2j+1)/3 (a safe range: the block exists there for every j <= 10; the exact range is a little larger at j = 8)?   Then T has a line with v on 0.
import sys,subprocess
from functools import lru_cache
from collections import defaultdict
@lru_cache(None)
def br(n):                      # branches below v on n nodes: a bare path, or a node whose children all are branches with 2 or more nodes
    if n==1: return ('()',)
    out=['('+x+')' for x in br(n-1)]
    return tuple(out+['('+''.join(f)+')' for f in forests(n-1,2,n-2) if len(f)>1])
@lru_cache(None)
def forests(n,lo,hi):           # multisets of branches with sizes in lo..hi, as sorted tuples
    if n==0: return ((),)
    out=[]
    for m in range(min(n,hi),lo-1,-1):
        c=n//m
        for k in range(1,c+1):
            for a in multi(m,k):
                for r in forests(n-k*m,lo,m-1): out.append(a+r)
    return tuple(out)
@lru_cache(None)
def multi(m,k):
    from itertools import combinations_with_replacement as C
    return tuple(C(br(m),k))
def kids(t):
    c=[];d=0;a=1
    for i in range(1,len(t)-1):
        d+=1 if t[i]=='(' else -1
        if d==0: c.append(t[a:i+1]);a=i+1
    return c
def marks(t):                   # (tree with q marked and its 2-legs taken off, k) for every node q of a branch with k >= 1 legs of 2 and another neighbour below or not
    c=kids(t);k=c.count('(())');out=[]
    if k and not(len(c)==1): out.append((''.join(x for x in c if x!='(())'),k,True))
    for x in set(c):
        for m,kk,top in marks(x):
            r=list(c);r.remove(x); out.append((''.join(r)+(m if not top else '<'+m+'>'),kk,False))
    return out
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        T=[]; 
        for f in forests(n-1,1,n-1):
            if len(f)<3: continue
            q=[]
            for m,k,_ in marks('('+''.join(f)+')'):
                if _: continue
                q.append((m,k))
            T.append((f,q))
        ask={}
        for f,q in T:
            for m,k in q:
                for j in range(1,k+1): ask['('+m.replace('<','['+'(())'*(k-j)).replace('>',']')+')',(2*j+1)//3]=None
        L=list(ask); P=[subprocess.Popen(['out/shallow'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) for _ in range(4)]
        from threading import Thread
        res=[None]*4
        def run(i): res[i]=P[i].communicate('\n'.join('%s %d'%x for x in L[i::4]))[0]
        th=[Thread(target=run,args=(i,)) for i in range(4)]; [x.start() for x in th]; [x.join() for x in th]
        for o in res:
            for l in o.splitlines(): a,t,b=l.split(); ask[a,int(t)]=int(b)
        S=defaultdict(lambda:[0,0,0]); ex=[]
        for f,q in T:
            if not q: S['no such q'][0]+=1; continue
            km=max(k for m,k in q); r=[ask['('+m.replace('<','['+'(())'*(k-j)).replace('>',']')+')',(2*j+1)//3] for m,k in q for j in range(1,k+1)]
            ok=max(r)>=0; S[km][0]+=1; S[km][1]+=ok; S[km][2]+=not ok and min(r)==-2
            if not ok: ex.append((km,'('+''.join(f)+')'))
        print(n,'nodes: legs-only trees',len(T),' by largest k: covered/all',{k:'%d/%d'%(v[1],v[0])+(' cap %d'%v[2] if v[2] else '') for k,v in sorted(S.items(),key=str)}); print('   not covered, largest k first:',[e for k,e in sorted(ex,reverse=True)[:5]],flush=True)
