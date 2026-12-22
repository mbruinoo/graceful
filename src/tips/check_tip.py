# check_tip.py count seed : statement (B) in full, from the definition.  Start lines (out/tipstart) -> rings on the path to q -> leaves on v -> block of legs on q;
# then: graceful, v on 0, right tree, and the marked tip comes off alone (delete it, close the gap, still graceful).
import sys,random,re; from collections import Counter,defaultdict
from anyblock import block; from hang import hang
from walls import graceful,iso
def alone(E,s,y): z=s[y]; r={u:x-(x>z) for u,x in s.items() if u!=y}; return graceful([e for e in E if y not in e],r)
def ring(t):                                                  # 2t+1 slots in the throat, q at depth t on the left: path with lengths 1..2t+1 across a new throat, end at depth t
    N=2*t+1
    def go(p,used,lens,path,c):
        if len(path)==N: return path if (path[-1]-c==t) else None
        for x in range(t+1,t+N+1):
            d=abs(x-p)
            if x in used or d in lens or d>N or (x>=c)==(p>=c): continue
            r=go(x,used|{x},lens|{d},path+[x],c)
            if r: return r
    for c in range(t+1,t+N+1):
        r=go(0,set(),set(),[],c)
        if r: return r
RING={t:ring(t) for t in range(5)}
def load(files):
    S={}
    for f in files:
        for l in open(f):
            a=l.split('|')
            if len(a)<6 or 'least t -1' in a[4]: continue
            A=tuple(map(int,a[0].split()[1:])); m=int(a[1].split()[1])
            if int(a[4].split()[-1])<5: S[A,m]=(int(a[4].split()[-1]),list(map(int,a[5].split())))
    return S
def tree(A,m):
    E=[];n=1;tips=[]
    for i,k in enumerate((m,)+A):
        p=0
        for _ in range(k): E.append((p,n)); p=n; n+=1
        if i: tips.append(p)
        else: q=p
    return E,q,tips
if __name__=='__main__':
    S=load(sys.argv[3:]); rnd=random.Random(int(sys.argv[2])); bad=0; C=Counter(); big=0; keys=sorted(S)
    for _ in range(int(sys.argv[1])):
        A,m=rnd.choice(keys); t,sl=S[A,m]; E,q,tips=tree(A,m); s=dict(enumerate(sl)); r=rnd.randint(0,12)
        lo=min(max(s[u],s[w]) for u,w in E); T=[y for y in tips if alone(E,s,y) and not (s[q]<s[y]<lo or lo<=s[y]<s[q])]
        for _r in range(r): 
            k=len(s); E,s=hang(E,s,q,[RING[t]],t); q=max(s)         # last node of the ring is the new q
        for _l in range(rnd.randint(1,6)): k=len(s); s[k]=k; E.append((0,k))
        B=None
        while not B: a,b=rnd.randint(1,120),rnd.choice([0,0,2,1,3]); B=block(a,b,t)
        E,s=hang(E,s,q,B,t); n=len(s); C[A]+=1; big=max(big,n)
        cnt=Counter(len(l) for l in B); ok=graceful(E,s) and s[0]==0 and cnt==Counter({2:a,3:b})-Counter() and any(alone(E,s,y) for y in T)
        bad+=not ok
    print('trees',sum(C.values()),'largest',big,'nodes, wrong',bad,dict(C))
