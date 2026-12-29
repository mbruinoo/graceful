# whole trees from the rows: 1000 instances of each join, then 1000 whole words of 28..1000 nodes. usage: build.py rows.txt
import sys,random
from collections import defaultdict
from common import *
sys.setrecursionlimit(10000)
def turn(col,num,first,last):
    size=[col.count(0),col.count(1)]
    return [size[c]-1-x for c,x in zip(col,num)]
class P:  # a piece: cap flag, word, entry p, exit place q, col, num, edges, first, last
    def __init__(s,cap,w,col,num,E,first,last):
        s.cap,s.w,s.col,s.num,s.E,s.first,s.last=cap,w,col,num,E,first,last
        s.p=None if cap else num[first]
        s.q=col.count(col[last])-1-num[last]
blocks=defaultdict(list);caps=defaultdict(list);n_b=0
for kind,a,w,q,nums in read(sys.argv[1]):
    col,num,E,first,last,cap=tree(kind,w,nums)
    if kind=='B':
        b=P(False,w,col,num,E,first,last);assert b.q==q and b.p==int(a)
        blocks[b.p].append(b)
        r=P(False,w[::-1],col,turn(col,num,first,last),E,last,first);blocks[r.p].append(r);assert r.p==q and r.q==int(a)
    else:
        c=P(True,w,col,num,E,first,last);assert c.q==q;caps[0].append(c)
        r=P(False,w[::-1]+'e',col,turn(col,num,first,last),E,last,cap);assert r.p==q and r.q==num[cap];blocks[r.p].append(r)
# chain = (col,num,edges,last,word)
CAP=([1],[0],[],0,'')
def asChain(c): return (c.col,c.num,c.E,c.last,c.w)
def merge_letter(a,b):
    v=sorted(BR[a]+BR[b])
    return next((k for k,x in BR.items() if x==v),None)
def glue(S,b,shared):
    col,num,E,x,w=S;size=[col.count(0),col.count(1)]
    Ec=col[x];Fc=1-Ec;f=b.first;fc=b.col[f]
    base=len(col);ncol=list(col);nnum=list(num);idx={}
    if shared:
        assert b.p==0 and size[Ec]-1-num[x]==0;m=merge_letter(w[-1],b.w[0]);assert m
    else:
        assert b.p==size[Ec]-1-num[x],'ring needs p = q'
    for i in range(len(b.col)):
        if shared and i==f: idx[i]=x; assert num[x]==b.num[i]+size[Ec]-1; continue
        same=b.col[i]==fc
        c=(Ec if same else Fc) if shared else (Fc if same else Ec)
        off=(size[Ec]-1 if same else size[Fc]) if shared else (size[Fc] if same else size[Ec])
        idx[i]=len(ncol);ncol.append(c);nnum.append(b.num[i]+off)
    nE=E+[(idx[a],idx[c]) for a,c in b.E]
    if not shared:nE.append((x,idx[f]))
    nw=w[:-1]+m+b.w[1:] if shared else w+b.w
    return (ncol,nnum,nE,idx[b.last],nw)
def expect_tree(w):
    from words import wordtree,canon
    return canon(wordtree(w))
def check(S,w=None):
    col,num,E,last,word=S
    n=len(col);assert is_sum(col,num,E) and alpha_ok(n,E,to_alpha(col,num))
    from words import canon,adj_of
    assert n==1+sum(SZ[c] for c in word)
    assert canon(adj_of(n,E))==expect_tree(word)
    if w is not None:assert word==w
random.seed(1)
allb=[b for l in blocks.values() for b in l];allc=caps[0]
def rand_chain():
    S=asChain(random.choice(allc))
    for _ in range(random.randrange(0,3)):
        q=S[0].count(S[0][S[3]])-1-S[1][S[3]]
        if blocks[q]:S=glue(S,random.choice(blocks[q]),False)
    return S
# joins
cnt=defaultdict(int);adds=defaultdict(int)
by_last=None
while cnt['ring']<1000:
    S=rand_chain();q=S[0].count(S[0][S[3]])-1-S[1][S[3]]
    if blocks[q]:check(glue(S,random.choice(blocks[q]),False));cnt['ring']+=1
ends0=[c for c in allc if c.q==0]
b0=[b for b in blocks[0]]
while cnt['shared']<1000:
    S=asChain(random.choice(ends0)) if random.random()<.5 else rand_chain()
    if S[0].count(S[0][S[3]])-1-S[1][S[3]]: continue
    b=random.choice(b0);m=merge_letter(S[4][-1],b.w[0])
    if not m:continue
    check(glue(S,b,True));cnt['shared']+=1;adds[S[4][-1]+b.w[0]]+=1
for i in range(1000):
    b=random.choice(allb);r=turn(b.col,b.num,b.first,b.last)
    assert is_sum(b.col,r,b.E) and r[b.last]==b.q and b.col.count(b.col[b.first])-1-r[b.first]==b.p;cnt['reversal']+=1
for i in range(1000):
    check(glue(CAP,random.choice(b0),False));cnt['cap']+=1
leaf=P(False,'e',[0],[0],[],0,0);k=0
while k<1000:
    S=rand_chain()
    if S[0].count(S[0][S[3]])-1-S[1][S[3]]==0:check(glue(S,leaf,False));k+=1
print('joins ok:',dict(cnt),'far leaf',k,'; additions seen:',len(adds),sorted(adds))
# whole words
idx=defaultdict(list);idxp=defaultdict(list);idx1=defaultdict(list);idxr=defaultdict(list)
for b in allb:
    idx[(b.p,b.w)].append(b)
    if b.q==0: idxp[(b.p,b.w[:-1])].append(b)     # may end in a part of a letter
    idx1[(b.p,b.w[1:])].append(b)                  # may start as the second part
    if b.q==0: idxr[(b.p,b.w[1:-1])].append(b) if len(b.w)>1 else None
MAXL=max(len(b.w) for b in allb)
def build(w):
    """w ends in e. search positions: (i, part) where part = letter already on node i, or None"""
    n=len(w);back={};stack=[]
    def add(state,val):
        if state not in back:back[state]=val;stack.append(state)
    add((0,None,0),None)
    for c in allc:
        L=len(c.w)
        if L<=n and w.startswith(c.w[:-1]):
            if w[L-1]==c.w[-1]:add((L,None,c.q),(None,c,False))
            elif c.q==0:add((L-1,c.w[-1],0),(None,c,False))
    while stack:
        st=stack.pop();i,part,q=st
        if i==n and part is None:break
        if i>=n:continue
        for L in range(1,min(MAXL,n-i)+1):
            if part is None:
                for b in idx[(q,w[i:i+L])]:add((i+L,None,b.q),(st,b,False))
                for b in idxp[(q,w[i:i+L-1])]:
                    if b.w[-1]!=w[i+L-1]:add((i+L-1,b.w[-1],0),(st,b,False))
            else:
                for b in idx1[(0,w[i+1:i+L])]:
                    if merge_letter(part,b.w[0])!=w[i]:continue
                    add((i+L,None,b.q),(st,b,True))
                if L>1:
                    for b in idxr[(0,w[i+1:i+L-1])]:
                        if merge_letter(part,b.w[0])==w[i] and b.w[-1]!=w[i+L-1]:add((i+L-1,b.w[-1],0),(st,b,True))
    else: return None
    path=[]
    while back[st]:
        prev,b,sh=back[st];path.append((b,sh));st=prev
        if st is None:break
    path.reverse()
    S=CAP
    for k,(b,sh) in enumerate(path):
        S=asChain(b) if (k==0 and b.cap) else glue(S,b,sh)
    return S
done=fail=par=0;big=0
letters=list(BR)
while done+fail<1000:
    mode=random.randrange(4);target=random.randrange(28,1001)
    if mode==0:pick=lambda:random.choice(letters)
    elif mode==1:
        per=[random.choice(letters) for _ in range(random.randrange(1,5))];it=[0]
        def pick(per=per,it=it):it[0]+=1;return per[it[0]%len(per)]
    elif mode==2:
        sub=random.sample(letters,random.randrange(1,4));pick=lambda sub=sub:random.choice(sub)
    else:pick=lambda:'e' if random.random()<.85 else random.choice(letters)
    v='';nodes=2
    while nodes<target:
        c=pick();v+=c;nodes+=SZ[c]
    if nodes>1000:continue
    w=v+'e'
    from words import wordtree
    a=wordtree(w)
    from decide_lib import parity
    if parity(a):par+=1;continue
    S=build(w)
    if S is None:fail+=1;print('NOT BUILT',w)
    else:check(S,w);done+=1;big=max(big,len(S[0]))
print('whole words built',done,'not built',fail,'parity words skipped',par,'largest',big,'nodes')
