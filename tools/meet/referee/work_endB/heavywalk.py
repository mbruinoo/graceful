# Referee end_B: check of "M-chains are heavy walks" tree by tree, with literal moves. usage: python3 heavywalk.py MAXN
# Classes: T, N, B, A as in src/endgame/eg.cpp (A = every legal two-leaf move, also those that are two graceful single
# inserts); E = A without those (what src/whyend/lines.cpp steps through). M is asked on every line of the chain but the full one.
# Only lines on complete M-chains (start edge to T) are counted. For each class and size: number of trees with an event, first example:
#  cover=  : a covered end x has the largest demand on the line before the move (ties count)     cover>  : strictly more than the other end
#  ever    : a covered end x had the largest demand on some earlier line of the chain
#  back    : the only heavy end passes from a dot a to a dot b placed strictly before a
#  notadj  : it passes between dots not joined in T
import sys, networkx as nx
from end_lib import *
N=int(sys.argv[1])
for n in range(3,N+1):
    ev={}; built=Counter(); total=0
    for T in nx.nonisomorphic_trees(n):
        total+=1; A={v:sorted(T[v]) for v in T}; sub={}
        def size(c,p):
            if (c,p) not in sub: sub[c,p]=1+sum(size(y,c) for y in A[c] if y!=p)
            return sub[c,p]
        def dem(at): S=set(at); return {x:sum(size(y,x) for y in A[x] if y not in S) for x in at}
        def M(at): d=dem(at); return max(d[at[0]],d[at[-1]])==max(d.values())
        cache={}
        def mv(at):
            if at not in cache: cache[at]=[z for z in moves(at,A) if M(z[0])]
            return cache[at]
        es=' '.join(f'{u}-{v}' for u,v in T.edges())
        for X in 'TNBAE':
            live={}
            def lv(at):
                if len(at)==n: return True
                if at not in live: live[at]=False; live[at]=any(X in s and lv(b) for b,s,_ in mv(at))
                return live[at]
            # state: line, slot of the older end (0,1 or -1 = same time), which ends were ever heavy
            def hv(at): d=dem(at); t=max(d.values()); return t,(t>0 and d[at[0]]==t, t>0 and d[at[-1]]==t)
            def uniq(at,h): return at[0] if h==(True,False) else at[-1] if h==(False,True) else None
            seen=set(); st=[]
            for u in T:
                for v in A[u]:
                    e=(u,v)
                    if M(e) and lv(e): st.append((e,-1,hv(e)[1]))
            built[X]+=bool(st); found={}
            while st:
                z=st.pop()
                if z in seen or len(z[0])==n: continue
                seen.add(z); at,old,evr=z; t,h=hv(at); d=dem(at)
                for b,s,new in mv(at):
                    if X not in s or not lv(b): continue
                    t2,h2=hv(b); o2=old; e2=list(evr)
                    for side in (0,1):
                        if b[-side]!=at[-side]:
                            x,u=at[-side],at[side-1]
                            if d[x]==t: found.setdefault('cover=',(at,b))
                            if d[x]>d[u]: found.setdefault('cover>',(at,b))
                            if evr[side]: found.setdefault('ever',(at,b))
                            o2=1-side; e2[side]=False
                    e2=(e2[0] or h2[0],e2[1] or h2[1])
                    a,c=uniq(at,h),uniq(b,h2)
                    if a is not None and c is not None and a!=c:
                        if c not in A[a]: found.setdefault('notadj',(at,b))
                        if (c==b[0])==(o2==0) and o2!=-1 and a in(b[0],b[-1]): found.setdefault('back',(at,b))
                    st.append((b,o2,e2))
            for k,w in found.items():
                q=ev.setdefault((X,k),[0,None]); q[0]+=1
                if q[1] is None: q[1]=(es,w)
    print(f'n={n} trees {total} with an M-chain {dict(built)}')
    for k in sorted(ev): print('   ',*k,ev[k][0],'trees; first: tree',ev[k][1][0],' line',ev[k][1][1][0],'->',ev[k][1][1][1])
    sys.stdout.flush()
