# walls.py kind n count seed : random legs-only trees of n nodes; build a line with v on 0 by: rest H with a throat line (search), block of short legs on q (rule).
import random,sys,subprocess; from collections import Counter
from anyblock import block; from hang import hang
def legsonly(n,rnd):                                          # parent list; node 0 = v
    while True:
        par=[-1,0,0,0]
        while True:
            kids=[[] for _ in par]
            for u,p in enumerate(par):
                if p>=0: kids[p].append(u)
            bad=[u for u in range(1,len(par)) if not kids[u] and par[u] and len(kids[par[u]])>1]
            if len(par)+len(bad)>=n: break
            par.append(rnd.randrange(len(par)))
        par+=bad; kids=[[] for _ in par]
        for u,p in enumerate(par):
            if p>=0: kids[p].append(u)
        if len(par)==n and len(kids[0])>2 and all(kids[u] or not par[u] or len(kids[par[u]])==1 for u in range(1,n)): return par,kids
def graceful(E,slot): n=len(slot); return sorted(slot.values())==list(range(n)) and sorted(abs(slot[u]-slot[w]) for u,w in E)==list(range(1,n)) and len(E)==n-1
def name(kids,u,q,drop): return ('[' if u==q else '(')+''.join(name(kids,w,q,drop) for w in kids[u] if w not in drop)+(']' if u==q else ')')
def iso(E,kids):                                              # is the built tree (root 0) the wanted one?
    adj={}
    for u,w in E: adj.setdefault(u,[]).append(w); adj.setdefault(w,[]).append(u)
    def c(u,p): return '('+''.join(sorted(c(w,u) for w in adj[u] if w!=p))+')'
    def k(u): return '('+''.join(sorted(k(w) for w in kids[u]))+')'
    return c(0,-1)==k(0)
if __name__=='__main__':
    kind,n,cnt,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rnd=random.Random(seed); sys.setrecursionlimit(10000); R=Counter(); deep=Counter(); show=[]
    srv=subprocess.Popen(['out/shallow','line'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    for _ in range(cnt):
        if kind=='hub':
            par,kids=legsonly(rnd.randint(8,16),rnd); q=rnd.choice([u for u in range(len(par)) if kids[u] or u==0]); b=rnd.choice([0,0,1,2,3,4])
            while (n-len(par)-3*b)%2: b=rnd.choice([0,1,2,3,4])
            a=(n-len(par)-3*b)//2
            if not a: continue
            # q must not turn into a node with a leaf beside legs: fine if q had no leaf child, or q = v
            if q and any(not kids[w] for w in kids[q]): q=0
            for l in [2]*a+[3]*b:
                p=q
                for _i in range(l): par.append(p); kids.append([]); kids[p].append(len(par)-1); p=len(par)-1
        else: par,kids=legsonly(n,rnd)
        best=None                                             # node with most short legs
        for u in range(n):
            two=[w for w in kids[u] if len(kids[w])==1 and not kids[kids[w][0]]]; thr=[w for w in kids[u] if len(kids[w])==1 and len(kids[kids[w][0]])==1 and not kids[kids[kids[w][0]][0]]]
            if best is None or len(two)+len(thr)>len(best[1])+len(best[2]): best=(u,two,thr)
        q,two,thr=best; res='no throat line of H with q at depth 9 or less'; seen=False
        for keep3 in ([0,1] if thr else [0]):                 # leave one leg of 3 in H if that helps
            srv.stdin.write(name(kids,0,q,set(two)|set(thr[keep3:]))+' 9\n'); srv.stdin.flush(); o=srv.stdout.readline().split(); t=int(o[2])
            if t==-2: res='H too large for the search'
            if t<0: continue
            B=block(len(two),len(thr)-keep3,t); deep[t]+=not seen; seen=True
            if not B: res='block out of range'; continue
            sl=list(map(int,o[3:])); st=[]; E=[]; i=0
            for ch in o[0]:
                if ch in '([':
                    if st: E.append((st[-1],i))
                    if ch=='[': qq=i
                    st.append(i); i+=1
                else: st.pop()
            E2,s2=hang(E,dict(enumerate(sl)),qq,B,t); assert graceful(E2,s2) and s2[0]==0 and iso(E2,kids); res='built and checked'; break
        R[res]+=1
        if res.startswith(('block','no')) and len(show)<3: show.append((name(kids,0,q,set(two)|set(thr)),'legs of 2: %d of 3: %d'%(len(two),len(thr))))
    print(kind,n,'nodes:',dict(R),' depth of q:',dict(sorted(deep.items()))); [print('   ',x) for x in show]
