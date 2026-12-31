"""Lemma S of spread_B.md as in its proof: an even permutation of 3^k positions as a list of steps.
A step (j, t): every line in direction j turns by t (an array over the positions, constant on lines)."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','check_weave_B'))
import numpy as np
from words import cycle_word
def dig(x,j): return x//3**j%3
def setd(x,j,c): return x+(c-dig(x,j))*3**j
# two columns i = c, c+1 of a 3x3 block (rows: digit j): swap j = 0, 1 in both.  (direction, turns of the three lines)
WORD=[('i',(0,0,1)),('j',(0,1,0)),('i',(0,1,0)),('j',(0,1,0)),('i',(0,2,2)),('j',(1,0,0))]
def apply(step,x):
    j,t=step;return x+((dig(x,j)+t[x])%3-dig(x,j))*3**j
def matching(adj,n):
    """perfect matching of a regular bipartite multigraph; adj[u] = list of (v, edge)"""
    mv={}
    def aug(u,seen):
        for v,e in adj[u]:
            if v not in seen:
                seen.add(v)
                if v not in mv or aug(mv[v][0],seen): mv[v]=(u,e);return True
        return False
    for u in adj: assert aug(u,set())
    return [e for _,e in mv.values()]
def layers(k,dest):
    """2k-1 maps, each changing one digit by a permutation on every line"""
    w=3**k;pos=np.arange(w);T=np.array(dest);out=[];back=[]
    for l in range(k-1):
        g={}
        for s in range(w): g.setdefault(pos[s]%3**l,[]).append(s)
        col=np.empty(w,int)
        for ss in g.values():
            rest=set(ss)
            for c in range(3):
                adj={}
                for s in sorted(rest): adj.setdefault(pos[s]//3**(l+1),[]).append((T[s]//3**(l+1),s))
                for s in matching(adj,0): col[s]=c;rest.discard(s)
            assert not rest
        A=np.empty(w,int);n=setd(pos,l,col);A[pos]=n;out.append((l,A));T2=setd(T,l,col);B=np.empty(w,int);B[T2]=T;back.append((l,B));pos,T=n,T2
    A=np.empty(w,int);A[pos]=T;return out+[(k-1,A)]+back[::-1]
def sort(k,dest):
    w=3**k;X=np.arange(w);steps=[];late=[]                      # late: swaps to be done at the end, as pairs of positions
    def do(j,t):
        nonlocal late
        s=(j,t);steps.append(s);late=[tuple(apply(s,np.array(p))) for p in late]
    for j,A in layers(k,dest):
        L=setd(X,j,0);im=np.stack([dig(A[setd(L,j,c)],j) for c in range(3)],1)
        odd=~((im[:,1]-im[:,0])%3==1);sw=np.array([1,0,2]);r0=np.where(odd,sw[im[:,0]],im[:,0])
        do(j,r0)                                                 # rotation; then swap 0,1 (digit j) where odd
        wait=odd.copy()
        for i in range(k):
            if i==j: continue
            e=[wait[setd(X,i,c)] for c in range(3)]              # constant on 3x3 blocks
            c=np.where(e[0]&e[1],0,np.where(e[1],1,np.where(e[0],2,-1)))   # columns c, c+1: (0,1), (1,2), (2,0)
            for d,t in WORD:
                t=np.array(t)
                do(*((i,np.where(c>=0,t[dig(X,j)],0)) if d=='i' else (j,np.where(c>=0,t[(dig(X,i)-c)%3],0))))
            wait=np.where(dig(X,i)==2,e[2]^e[0]^e[1],False)
        if wait.any(): a=int(X[wait][0]);late.append((np.int64(setd(a,j,0)),np.int64(setd(a,j,1))))
        assert wait.sum() in(0,3)
        # a waiting swap is done "now": all later steps carry it along
    assert len(late)%2==0
    for n in range(0,len(late),2):
        (a,b),(c,d)=late[n],late[n+1];pts=[int(x) for x in {a,b,c,d}];m={x:x for x in pts}
        # after all steps the late swaps are to be done in the order in which they arose
        for u,v in((a,b),(c,d)): m={x:(v if y==u else u if y==v else y) for x,y in m.items()}
        cur={x:x for x in pts}                                   # position -> origin
        for x in pts:
            y=m[x];at=next(p for p,o in cur.items() if o==x)
            if at!=y:
                z=next(p for p in pts if p not in(at,y) and m[cur[p]]!=p)
                for jj,bb,e in cycle_word(k,at,y,z):
                    t=np.where(setd(X,jj,0)==setd(bb,jj,0),e%3,0);steps.append((jj,t))
                cur[y],cur[z],cur[at]=cur[at],cur[y],cur[z]
    return steps
def stages(k,step):
    """a step as two plain stages"""
    j,t=step;w=3**k;X=np.arange(w);out=[]
    d1=np.where(t==1,-1,1);up=sum((dig(X,i)+1)%3*3**i for i in range(k) if i!=j)
    m1=up+(dig(X,j)+d1)%3*3**j;d2=np.empty(w,int);d2[m1]=np.where(t==2,1,-1)
    m2=sum((dig(X,i)-1)%3*3**i for i in range(k) if i!=j)+(dig(X,j)+d2)%3*3**j
    return m1,m2
if __name__=='__main__':
    r=np.random.default_rng(1)
    for k,n in((2,30),(3,30),(4,20),(5,10),(6,4),(7,1)):
        w=3**k;mx=0
        for a in range(n):
            p=r.permutation(w) if a!=1 else np.arange(w)[::-1].copy()
            if a==2: p=np.arange(w);p[[0,1,w-1,w-2]]=p[[1,0,w-2,w-1]]
            # parity
            seen=np.zeros(w,bool);o=0
            for x in range(w):
                c=0
                while not seen[x]: seen[x]=True;x=p[x];c+=1
                o^=(c>0 and c%2==0)
            if o: p[[3,4]]=p[[4,3]]
            S=sort(k,p);x=np.arange(w)
            for s in S:
                for m in stages(k,s):
                    assert (np.sort(m+np.arange(w))==np.arange(w)+(w-1)//2).all() and len(set(m))==w;x=m[x]
            assert (x==p).all();mx=max(mx,len(S))
        print('Lemma S, w = 3^%d: %d permutations right, most steps %d, bound %d'%(k,n,mx,20*k*k-22*k+3))
