# split.py N [SHOW]: for every rooted tree (T, v) on N dots with >= 2 spares: does it split by the gluing lemma into smaller parts that are known good (tables.sh N first)?
# kinds: leaf = H is one leaf of w (throat insert); big = H has 3 dots or more; root = all leaves of v off, the rest H serves every leaf with v on slot 0
import sys,itertools
from collections import Counter
sys.setrecursionlimit(9999)
def parse(t):
    P=[];st=[]
    for c in t:
        if c=='(':P.append(st[-1] if st else -1);st.append(len(P)-1)
        else:st.pop()
    C=[[] for _ in P]
    for i,p in enumerate(P):
        if p>=0:C[p].append(i)
    return P,C
def enc(C,x,m=-1,skip=()):
    s=''.join(sorted((enc(C,y,m,skip) for y in C[x] if y not in skip),reverse=True))
    return ('['+s+']') if x==m else '('+s+')'
N=int(sys.argv[1]);SH=len(sys.argv)>2;thr=set();hh=set()
for n in range(2,N+1):
    for l in open(f'out/hh{n}'):
        q=l.split()
        if int(q[6])>0:hh.add(q[0])
    if n>=3:
        for l in open(f'out/tl{n}'):
            q=l.split();P,C=parse(q[0])
            for w in q[1:]:thr.add(enc(C,0,int(w)))
cnt=Counter();irr=[]
for l in open(f'out/tl{N}'):
    t=l.split()[0];P,C=parse(t);k=set()
    sp=[y for y in C[0] if not C[y]]
    if len(sp)<len(C[0]) and enc(C,0,-1,sp) in hh:k.add('root')
    for w in range(1,len(P)):
        ch=C[w]
        if not ch or 'big' in k:continue
        for r in range(1,len(ch)+1):
            for B in itertools.combinations(ch,r):
                if r==1 and not C[B[0]]:
                    if 'leaf' in k:continue
                    K='leaf'
                else:K='big'
                if K in k:continue
                keep=[y for y in ch if y not in B]
                if enc([B if i==w else c for i,c in enumerate(C)],w) in hh and enc(C,0,w,B) in thr:k.add(K)
    cnt['+'.join(sorted(k)) or 'none']+=1
    if not k:irr.append(t)
print(N,'trees',sum(cnt.values()),dict(cnt),'do not split',len(irr))
if SH:print('\n'.join(irr[:int(sys.argv[2])]))
