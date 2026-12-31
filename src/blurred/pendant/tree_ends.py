"""Whole trees for src/blurred/PENDANT.md. Builder of notes/proofs/check_long_stretches_fresh/tree.py (rows, batches, zones of
spread_B) with: k odd, rows for nodes with any number of pendant leaves, an end node with leaves (z2), and mode 2: two of them.
mode 4: four long legs, all four ends and the centre with leaves (window81.json, part 7).
usage: tree_ends.py seed k leaves R spread outfile mode(1|2|4) cuts"""
import sys, random, numpy as np
import os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../notes/proofs/check_long_stretches_fresh'))
from rows import *
seed,k,Lv,R0,spr,out,mode,cuts=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6],int(sys.argv[7]),int(sys.argv[8])
assert k%2 or mode==4; random.seed(seed); w=3**k; q=(w-1)//2; K=40*k*k+2; V=4*(K+3); P1=P(k); Pi=stage(k,[-1]*k)
inv=lambda th:[x for _,x in sorted((t,p) for p,t in enumerate(th))]
P1i=inv(P1)
if mode==4: adj={0:[1,2,3,4],1:[0],2:[0],3:[0],4:[0]}
else:
    # shape: random tree without nodes of degree 2
    while True:
        adj={0:[1],1:[0]}
        while True:
            lv=[v for v in adj if len(adj[v])==1]
            if len(lv)>=Lv: break
            v=random.choice(list(adj)); n=2 if len(adj[v])==1 else 1
            for _ in range(n): x=len(adj); adj[x]=[v]; adj[v].append(x)
        if len(lv)==Lv and all(len(a)!=2 for a in adj.values()) and (mode==1 or max(map(len,adj.values()))==3): break
    for _ in range(cuts):
        u=random.choice(list(adj)); v=random.choice(adj[u]); x=len(adj); adj[x]=[u,v]; adj[u][adj[u].index(v)]=x; adj[v][adj[v].index(u)]=x
deg={v:len(a) for v,a in adj.items()}
leaves=[v for v in adj if deg[v]==1]; branch=[v for v in adj if deg[v]>1]
E0=[(u,v) for u in adj for v in adj[u] if u<v]; m=len(E0)
z2=random.choice(leaves); last=[e for e in E0 if z2 in e][0]; E0.remove(last); random.shuffle(E0); E0.append(last)
lam=[int(R0*w/m*random.uniform(1/spr,spr)) for _ in E0]; N=sum(lam)
if mode==4:                      # ends 1, 2 of the window on the other side than the centre
    z2=E0[-1][1]; z4=[v for v in(1,2,3,4) if v!=z2]
    for i in range(3): lam[i]|=1
    lam[3]=N-sum(lam[:3]); N=sum(lam)
side={0:0}; todo=[0]; le={frozenset(e):l for e,l in zip(E0,lam)}
while todo:
    u=todo.pop()
    for v in adj[u]:
        if v not in side: side[v]=(side[u]+le[frozenset((u,v))])%2; todo.append(v)
# Lemma 3
z=random.choice([l for l in leaves if l!=z2]) if mode!=4 else z4[0]; rest=[l for l in leaves if l not in(z,z2)]; random.shuffle(rest); got={}
for v in branch: got[v]=[rest.pop() for _ in range(deg[v]-2)]
assert not rest
WIN=mode==4
own=lambda v:[l for l in got[v] if side[l]==side[v]]; oth=lambda v:[l for l in got[v] if side[l]!=side[v]]
def swap(u,a,v,b): got[u].remove(a); got[v].remove(b); got[u].append(b); got[v].append(a)
big=lambda:random.choice([1,2,5,w,5*w])
if WIN: rest=got[0]; got[0]=[]; branch_all=branch; branch=[]
lost={v:big() for v in branch if deg[v]==2 or mode==2 or random.random()<.6}; lost[z2]=1+big()   # one leaf at an end node only lengthens the stretch
if mode==2 or WIN: lost[z]=1+big()
if WIN: x1,x2=rest; lost.update({x1:1+big(),x2:1+big(),0:big()})
B0=[v for v in branch if v not in lost]; B1=[v for v in branch if v in lost]
pool=sorted((l for v in B1 for l in got[v]),key=lambda l:side[l])      # hand out sorted by side: at most one node gets both sides
for v in B1: got[v]=[pool.pop() for _ in range(deg[v]-2)]
while True:
    odd=[v for v in B0 if len(own(v))%2]; done=True
    for u in odd:
        for v in odd:
            if u==v: continue
            if side[u]!=side[v]: swap(u,own(u)[0],v,own(v)[0]); done=False
            elif oth(u): swap(u,oth(u)[0],v,own(v)[0]); done=False
            if not done: break
        if not done: break
    if done: break
mix=[v for v in B1 if len(own(v))%2 and oth(v)]; assert len(mix)<=1
pairs=[]; cen=('z',z); how='z'
while len(odd)>=2: pairs.append((odd.pop(),odd.pop()))
if odd:
    v=odd[0]
    if side[z]!=side[v]: a=own(v)[0]; got[v].remove(a); got[v].append(z); cen=('z',a)
    elif oth(v): a=oth(v)[0]; got[v].remove(a); got[v].append(z); cen=('z',a)
    elif mix: y=mix.pop(); swap(v,own(v)[0],y,[l for l in got[y] if side[l]!=side[v]][0]); how='v against mixed'
    else: got[v].append(z); cen=('v',v)
if mix:
    y=mix.pop(); assert cen[0]=='z' and cen[1] not in lost; a=cen[1]; l=[l for l in got[y] if side[l]!=side[a]][0]; got[y].remove(l); got[y].append(a); cen=('z',l); how='mixed against z'
singles=[v for v in branch if cen!=('v',v) and not any(v in p for p in pairs)]
for v in singles: assert v in lost or len(own(v))%2==0
for v in B1: assert not(len(own(v))%2 and oth(v))
assert WIN or sorted(l for v in got for l in got[v])==sorted(l for l in leaves if l!=z2 and l!=cen[1]) and all(len(got[v])==deg[v]-2+(cen==('v',v)) for v in branch)
if out=='LEMMA': print(how,cen[0],'pairs' if pairs else '-',any(len(own(v))%2 for v in singles)); sys.exit()
rowsL=[('s',v) for v in singles]+[('p',)+p for p in pairs]; random.shuffle(rowsL)
OO=sum(3**i for i in range(1,k,2)); EE=sum(3**i for i in range(0,k,2)); assert k%2==0 or EE==3*OO+1
def window(v):
    """one or two stages for a single node: e1, e2, own-leaf positions, positions of other-side leaves (next row), pendant positions (next row)"""
    A,b,c=len(own(v)),len(oth(v)),lost.get(v,0)
    if A%2==0:
        ow=[q+s*d for d in range(1,A//2+1) for s in(1,-1)]
        e1=[(q,i) for i in range(c)]+[(q if p in ow else p,c+P1[p]) for p in range(w)]+[(q,c+w+i) for i in range(b)]
        e2=[(p,P1[p-b-c]) for p in range(b+c,w+b+c)] if b+c else None
        return e1,e2,ow,[c+i for i in range(b)],list(range(c))
    assert b==0 and c>=1; f=c-1                                       # the odd row (Lemma 2 of PENDANT.md)
    ow=[2*OO]+[q+s*d for d in range(1,(A-1)//2+1) for s in(1,-1)]
    ch={OO:1+EE,0:1+EE+2*OO,2*EE+OO:1+2*EE,EE+2*OO:1+q}; assert not set(ch)&set(ow)
    e1=[(q,i) for i in range(f)]+[(q,f),(q,f+1+2*OO)]+[(q if p in ow else p,f+ch.get(p,1+P1[p])) for p in range(w) if p!=2*OO]
    e2=[(f,EE)]+[(f+1+u,P1[u]) for u in range(w) if u!=2*OO]
    return e1,e2,ow,[],list(range(f))+[f+1+2*OO]
def need(r):
    if r[0]=='s': _,_,ow,ot,_=W_[r[1]]; m1={y:x for x,y in W_[r[1]][0]}; return [q]+ow+[m1[y] for y in ot]
    _,g=row52(k,deg[r[1]]-2,deg[r[2]]-2); return [q-4,q-1]+list(g)
W_={v:window(v) for v in singles}
Sb=sum(len(oth(v)) for v in singles)+(-2 if WIN else 0); N0=N; N+=sum(lost.values()); pl=[]
s53=((N0-4*q*(q+1)-Sb)*pow(2,-1,w))%w
# ---- state
EL=[];EH=[]
def emit(sd,a,b):
    a=np.asarray(a,dtype=np.int64); b=np.asarray(b,dtype=np.int64)
    EL.append(a if sd==0 else b); EH.append(b if sd==0 else a)
lab={}
c_side=side[cen[1]]; sd=c_side; free=[0,0]
def fan(sd0,emit):
    fr=[0,0]
    for h in range(1,q+1):
        a,b,c=(h-1)**2,h*(h-1),h*h
        emit(sd0,[a+h-1+i for i in range(h)]+[a+i for i in range(h)],[b+i for i in range(h)]+[b+h+i for i in range(h)])
        if h<q: emit(sd0,[c+h+1+i for i in range(h)]+[c+i for i in range(h)],[b+i for i in range(h)]+[b+h+i for i in range(h)])
        else: X=[x for x in range(w) if x!=q]; emit(sd0,[c+x for x in X],[b+P1[x] for x in X])
fan(sd,emit)
start=q*q; other=q*(q+1); t=2*q; F=2*q*(q+1)
born={}; pc={}; pieces={}; st=[None]*w; nid=0
def newp(kind,sts,base,node=None):
    global nid
    nid+=1; pieces[nid]=dict(kind=kind,s=set(sts),base=base,node=node,own=None)
    for x in sts: pc[x]=nid
    return nid
def news(row): 
    global nid
    nid+=1; born[nid]=row; return nid
def length(i): return pieces[i]['base']+sum(t-born[x] for x in pieces[i]['s'])
def endstrand(x,row):
    """strand x ends in a node of row `row`; returns its arc's other strand and length so far without that strand"""
    p=pieces.pop(pc[x]); assert p['kind']=='arc'
    y,=p['s']-{x}; return y,p['base']+row-born[x],p
def join(x,y,row):
    px,py=pc[x],pc[y]; assert px!=py
    a,b1,p=endstrand(x,row); b,b2,p2=endstrand(y,row); assert p['own']==p2['own']
    i=newp('arc',[a,b],b1+b2); pieces[i]['own']=p['own']
# fan arcs from real tracing by (*)
for x in range(w):
    if x==q: continue
    y=P1i[w-2-P1[x]]; assert y!=x and y!=q
    if x<y: st[x]=news(None); st[y]=news(None); newp('arc',[st[x],st[y]],0)
# true lengths: every arc: count by tracing the edges of the fan
def fanlen():
    nb={}
    for L,H in zip(EL,EH):
        for a,b in zip(L.tolist(),H.tolist()): nb.setdefault((0,a),[]).append((1,b)); nb.setdefault((1,b),[]).append((0,a))
    for x in range(w):
        if x==q: continue
        p=(sd,start+x); prev=None; n=0
        while True:
            nx=[y for y in nb[p] if y!=prev]
            if not nx: break
            prev,p=p,nx[0]; n+=1
        y=p[1]-start; assert p[0]==sd and pc[st[x]]==pc[st[y]] and x!=y
        pieces[pc[st[x]]]['base']=n
fanlen()
for x in st:
    if x: born[x]=t
def plain(th):
    global start,other,sd,t,st,F
    assert F==start+other+q
    emit(sd,np.arange(start,start+w),other+np.asarray(th)); F+=w
    s2=[None]*w
    for p in range(w): s2[th[p]]=st[p]
    st=s2; start,other=other,start+w; sd^=1; t+=1
def run(L):
    for th in L: plain(th)
def pad(L,n):
    r=n-len(L); assert r>=2 or r==0
    if r==0: return L
    return L+([P1]*3 if r%2 else [])+[P1,Pi]*((r-3 if r%2 else r)//2)
def leaf(l,x,row,lb): 
    y,b,p=endstrand(x,row); newp('stub',[y],b,l); lab[l]=lb
def branchnode(v,x,news_):
    y,b,p=endstrand(x,t); newp('stub',[y],b,v)
    for n in news_: newp('stub',[n],0,v)
def put(edges):
    emit(sd,[start+a for a,_ in edges],[other+b for _,b in edges])
if cen[0]=='z':
    st[q]=news(t); newp('stub',[st[q]],0,cen[1]); lab[cen[1]]=(sd,start+q); c=lost.get(z,0) if cen[1]==z else 0
    if not c: plain(P1)
    else:
        put([(q,i) for i in range(c)]+[(p,c+P1[p]) for p in range(w)]); pl.extend((z,(sd^1,other+i)) for i in range(c))
        emit(sd^1,[other+c+u for u in range(w)],[start+w+P1[u] for u in range(w)]); st=[st[P1i[P1i[r]]] for r in range(w)]
        start,other=start+w,other+w+c; t+=2; F+=2*w+c
else:
    v=cen[1]; a=len(got[v]); assert a%2==0 and a==deg[v]-1
    ow=[q+s*d for d in range(1,a//2+1) for s in(1,-1)]
    put([(q if p in ow else p,P1[p]) for p in range(w)]); lab[v]=(sd,start+q)
    for l,p in zip(got[v],ow): leaf(l,st[p],t,(sd,start+p)); st[p]=news(t); newp('stub',[st[p]],0,v)
    st[q]=news(t); newp('stub',[st[q]],0,v)
    s2=[None]*w
    for p in range(w): s2[P1[p]]=st[p]
    st=s2; start,other=other,start+w; sd^=1; t+=1; F+=w
def special(r):
    global start,other,sd,t,st,F
    vs=r[1:]; assert all(side[v]==sd for v in vs)
    if r[0]=='s':
        v=vs[0]; e1,e2,ow,ot,pe=W_[v]; put(e1); lab[v]=(sd,start+q); X=w+len(ot)+len(pe)
        pl.extend((v,(sd^1,other+i)) for i in pe); src={y:x for x,y in e1}
        N_=[news(t) for _ in range(deg[v]-1)]; branchnode(v,st[q],list(N_))
        for l,p in zip(own(v),ow): leaf(l,st[p],t,(sd,start+p))
        for l,y in zip(oth(v),ot): leaf(l,st[src[y]],t+1,(sd^1,other+y))
        bad=set(ot)|set(pe); nx=[None if y in bad else (N_.pop() if src[y]==q else st[src[y]]) for y in range(X)]; assert not N_
        if e2 is None: st=nx; start,other=other,start+w; sd^=1; t+=1; F+=w
        else:
            emit(sd^1,[other+a for a,_ in e2],[start+w+y for _,y in e2]); s2=[None]*w
            for a,y in e2: s2[y]=nx[a]
            assert None not in s2; st=s2; start,other=start+w,other+X; t+=2; F+=w+X
    else:
        (ed,),g=row52(k,deg[vs[0]]-2,deg[vs[1]]-2); put(ed); nx=[None]*w
        for p in range(w): nx[P1[p]]=st[p]
        for v,rr in zip(vs,(q-4,q-1)):
            lab[v]=(sd,start+rr); N_=[news(t) for _ in range(deg[v]-1)]; branchnode(v,st[rr],N_)
            pos=[p for p in g if g[p]==rr]; assert len(pos)==len(got[v])
            for l,p in zip(got[v],pos): leaf(l,st[p],t,(sd,start+p))
            for p,n in zip([rr]+pos,N_): nx[P1[p]]=n
        st=nx; start,other=other,start+w; sd^=1; t+=1; F+=w
def sorting(want,n):
    """want: position -> strand; bring them there in n stages"""
    where={x:p for p,x in enumerate(st)}; pi=[None]*w
    for p,x in want.items(): pi[where[x]]=p
    fr=[p for p in range(w) if pi[p] is None]; ta=[p for p in range(w) if p not in want]
    for a,b in zip(fr,ta): pi[a]=b
    if not even(pi): a,b=fr[:2]; pi[a],pi[b]=pi[b],pi[a]
    run(pad(sortS(pi,k),n))
def add(v,p): return und([(x+y)%3 for x,y in zip(dig(p,k),v)])
def avoid(bad,needp):
    ex={tuple((a-b)%3 for a,b in zip(dig(z_,k),dig(y,k))) for y in bad for z_ in needp}
    while True:
        v=tuple(random.randrange(3) for _ in range(k))
        if v not in ex: return list(v)
# the window of part 7
def window4():
    """rows 0..3; lost leaves are put in when the split point of their node is reached"""
    global start,other,sd,t,st,F
    import json
    J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'window81.json'))); assert w==81
    Wd=[w,w-2,w,w]; sp=[(x1,q),(0,q-1),(x2,q),None]
    # which strands of row 0 are needed: follow every row number upwards / downwards
    nb={}
    for i,e in enumerate(J):
        for a,b in e: nb.setdefault((i,a),[]).append((i+1,b)); nb.setdefault((i+1,b),[]).append((i,a))
    special={(i,o):v for i,(v,o) in enumerate(sp[:3])}; seen=set(); want=[]
    for p in range(w):
        c=[(0,p)]; s_={(0,p)}
        while c:
            for y in nb.get(c.pop(),[]):
                if y not in s_: s_.add(y); c.append(y)
        tops=[y for y in s_ if y[0]==0]; bot=[y for y in s_ if y[0]==3]; assert sum(len(nb.get(y,[])) for y in s_)//2==len(s_)-1,'cycle'
        assert len([y for y in s_ if y in special])<=1
        if len(tops)>1 or any(y in special or sum(z_[0]==y[0]-1 for z_ in nb.get(y,[]))==2 for y in s_): want+=tops
    want=sorted(set(want)); arcs=[i for i in pieces if pieces[i]['kind']=='arc']; assert len(arcs)>=len(want),(len(arcs),len(want))
    random.shuffle(arcs); sorting({p[1]:min(pieces[a]["s"]) for p,a in zip(want,arcs)},K+(side[x1]-sd-K)%2)
    global needed; needed=len(want)
    cur=[[x] for x in st]                                          # strands arriving at each number of the row
    for i in range(3):
        node,o=sp[i]; c=lost[node]; n_other=0 if i==0 else None
        base=start; ob=other; F0=F
        put([(o,j) for j in range(c)]+[(a,c+b) for a,b in J[i]]); assert start+o+other==F,'split point'
        lab[node]=(sd,start+o); pl.extend((node,(sd^1,other+j)) for j in range(c))
        dn={}
        for a,b in J[i]: dn.setdefault(a,[]).append(b)
        nx=[[] for _ in range(Wd[i+1])]
        for a in range(Wd[i]):
            u,d=cur[a],dn.get(a,[])
            if a==o:
                assert len(u)==1 and len(d)==deg[node]-1
                if d: N_=[news(t) for _ in d]; branchnode(node,u[0],N_); [nx[b].append(s_) for b,s_ in zip(d,N_)]
                else: leaf(node,u[0],t,(sd,start+o))
            elif len(u)==1: assert len(d)==1; nx[d[0]].append(u[0])
            elif len(u)==2: assert not d; join(u[0],u[1],t)
            else: s1,s2=news(t),news(t); newp('arc',[s1,s2],0); nx[d[0]].append(s1); nx[d[1]].append(s2)
        cur=nx; F+=len(J[i])+c; start,other=other+c,start+Wd[i]; sd^=1; t+=1
    assert all(len(x)==1 for x in cur) and F==start+other+q; st=[x[0] for x in cur]
if WIN: window4()
# batches
bat=[]
for r in rowsL:
    tt=len(need(r))
    if bat and bat[-1][1]+tt<=w**.5: bat[-1][0].append(r); bat[-1][1]+=tt
    else: bat.append([[r],tt])
def through(r):
    """position map of the row (surviving strands) and positions of begun strands after it"""
    nd=set(need(r))
    if r[0]=='s':
        e1,e2,ow,ot,pe=W_[r[1]]; f={}; beg=[]; m2=dict(e2) if e2 else {y:y for y in range(w)}
        for x,y in e1:
            if y in ot or y in pe: continue
            if x==q: beg.append(m2[y])
            else: f[x]=m2[y]
        return f,beg,(2 if e2 else 1)
    f={p:P1[p] for p in range(w) if p not in nd}; return f,[P1[p] for p in nd],1
for B,_ in bat:
    # plan
    cur={p:p for p in range(w)}      # position now -> position in first row (or None if begun)
    want=[];vs=[];par=0
    for i,r in enumerate(B):
        if i:
            n=2+((side[B[i][1]]-side[B[i-1][1]]-through(B[i-1])[2])%2)
            v=avoid([p for p,o in cur.items() if o is None],need(r)); vs.append((v,n))
            cur={add(v,p):o for p,o in cur.items()}
        for p in need(r): assert cur[p] is not None; want.append(cur[p])
        f,beg,_n=through(r); cur={f[p]:o for p,o in cur.items() if p in f}
        for p in beg: assert p not in cur; cur[p]=None
        assert len(cur)==w
    assert len(set(want))==len(want)
    arcs=[i for i in pieces if pieces[i]['kind']=='arc']; random.shuffle(arcs)
    want={p:min(pieces[a]['s']) for p,a in zip(want,arcs)}
    sorting(want,K+((side[B[0][1]]-sd-K)%2))
    for i,r in enumerate(B):
        if i: run(translation(k,*vs[i-1]))
        special(r)
for _ in range(s53):
    ln={i:length(i) for i in pieces if pieces[i]['kind']=='arc'}; best=None
    for p in range(0,w,3):
        tr=[st[p+a] for a in range(3)]
        if any(pc[x] not in ln for x in tr): continue
        mxl=max(ln[pc[x]] for x in tr)
        if best is None or mxl<best[0]: best=(mxl,p,tr)
    _,p,tr=best; a=[a for a in range(3) if pc[tr[a]]!=pc[tr[(a+1)%3]]][0]
    v=[(1-y)%3 for y in dig(p+a,k)]; run(translation(k,v,2)); ed=row53(k)
    x,y=st[q],st[q+1]; join(x,y,t+1); put(ed[0]); nx=[None]*(w+1)
    n1,n2=news(t),news(t); newp('arc',[n1,n2],0)
    for (a_,b_) in ed[0]:
        if b_: nx[b_]=st[a_] if a_<w else (n1 if b_==q else n2)
    emit(sd^1,[other+a_ for a_,_ in ed[1]],[start+w+1+c for _,c in ed[1]]); s2=[None]*w
    for a_,c in ed[1]: s2[c]=nx[a_]
    st=s2; start,other=start+w+1,other+w+1; t+=2; F+=2*w+2
hh=t; t0=t
# second part
l2=[];h2=[]
def em2(s_,a,b): l2.append(np.asarray(a,dtype=np.int64)); h2.append(np.asarray(b,dtype=np.int64)) # l2 = side of first row of the fan
fan(0,em2); c2=lost[z2]; pos2=[q*(q+1)+i for i in range(c2)]
em2(0,[q*q+q]*c2+[q*q+p for p in range(w)],pos2+[q*(q+1)+c2+P1[p] for p in range(w)]); em2(0,[q*q+w+P1[p] for p in range(w)],[q*(q+1)+c2+p for p in range(w)]) # last row on the other side, start q(q+1), other q*q+w
U2=2*q*(q+1)+2*w+c2; assert (N-F-U2)%w==0; R=(N-F-U2)//w; assert R>0
A2,A2o=q*q+w,q*(q+1)+w+c2; pend2=set((1,y) for y in pos2)
# caps: trace
nb={}
for L,H in zip(l2,h2):
    for a,b in zip(L.tolist(),H.tolist()): nb.setdefault((0,a),[]).append((1,b)); nb.setdefault((1,b),[]).append((0,a))
caps=[];seen=set()
for x in range(w):
    if x in seen: continue
    p=(0,A2+x);prev=None;n=0
    while True:
        nx=[y for y in nb[p] if y!=prev and y not in pend2]
        if not nx: break
        prev,p=p,nx[0]; n+=1
    if p[0]==0 and p[1]>=A2: y=p[1]-A2; seen|={x,y}; caps.append((w-1-x,w-1-y,n))
    else: assert p==(0,q*q+q) and n==2; zpos=w-1-x; seen.add(x)
assert len(caps)==q
# shares
stubs={}
for i,p in pieces.items():
    if p['kind']=='stub': stubs.setdefault(p['node'],[]).append(i)
assert all(len(stubs[v])==deg[v] for v in deg if v!=z2)
arcs=[i for i,p in pieces.items() if p['kind']=='arc']; random.shuffle(arcs); capl=list(caps); random.shuffle(capl)
gmax=2*R+max(length(i) for i in arcs)+max(c[2] for c in caps); maxarc=max(length(i) for i in arcs)
G=[];FF=0;LL=0;e=[];ends=[]
for i in range(m-1):
    u,v=E0[i]; a,b=stubs[u].pop(),stubs[v].pop(); c=capl.pop(); ends.append((a,b)); mine=[a,b]; mc=[c]
    FF+=length(a)+length(b)+2*R+c[2]; LL+=lam[i]
    while LL-FF>gmax/2: x=arcs.pop(); c=capl.pop(); mine.append(x); mc.append(c); FF+=length(x)+c[2]+2*R
    for x in mine: pieces[x]['own']=i
    G.append(mc); assert (LL-FF)%2==0 and abs(LL-FF)<=gmax/2; e.append((LL-FF)//2)
o=[x for x in E0[-1] if x!=z2][0]; ends.append((stubs[o].pop(),)); pieces[ends[-1][0]]['own']=m-1
for x in arcs: pieces[x]['own']=m-1
G.append(capl); assert len(arcs)==len(capl)
share=[2*len(g) for g in G]; share[-1]+=1; assert sum(share)==w
# exchange rows
lo,hi=R//10+1,9*R//10
def place():
    rw=[]
    for i in range(m-1):
        x=-(-R//10)*(1 if e[i]>=0 else -1)
        for d in(e[i]+x,-x):
            for _ in range(5000):
                r2=random.randrange(lo,hi); r=r2+d
                if lo<=r<=hi and r%V>=K+3 and r2%V>=K+3 and all(abs(r-y)>=4 and abs(r2-y)>=4 for y,_,_ in rw): break
            else: return None
            rw+=[(r,i,i+1),(r2,i+1,i)]
    rw.sort(); c=list(share); z=0
    while z<len(rw):
        u=rw[z][0]//V; y=z
        while y<len(rw) and rw[y][0]//V==u: y+=1
        for S in range(m):
            if (c[S]-(1 if S==m-1 else 2))//2<4*sum(1 for _,a,b in rw[z:y] if a==S): return None
        for _,a,b in rw[z:y]: c[a]-=2; c[b]+=2
        z=y
    return rw
for _ in range(4000):
    X=place()
    if X: break
else: print('stop: no placing',seed,'shares',share); sys.exit(0)
if (R-hi)<K+V: assert R-(X[-1][0]//V+1)*V>=K,"R too small"
def goto(r):
    while t-t0<r: run([P1]) if (r-(t-t0))%2 else run([P1,Pi])
up,dn=row54(k); upm=[None]*w; dnm=[None]*w
for a,b in up: upm[a]=b
two=[p for p in range(w) if p in(q-3,q-2)]
def exch(a,b):
    global st
    for x,y in((4,5),(3,7)):
        assert pieces[pc[st[x]]]['own']==a==pieces[pc[st[y]]]['own']; join(st[x],st[y],t+1)
    plain_e(up); st2=[None]*w
    for x,y in up:
        if x not in(3,4,5,7): st2[y]=OLD[x]
    nw=[]
    for own_ in(a,b): s1,s2=news(t),news(t); pieces[newp('arc',[s1,s2],0)]['own']=own_; nw.append([s1,s2])
    if random.random()<.5: nw.reverse()
    pend={q-3:nw[0],q-2:nw[1]}; plain_e(dn); st3=[None]*w
    for x,y in dn: st3[y]=pend[x].pop() if x in pend else st2[x]
    assert None not in st3; st[:]=st3
def plain_e(ed):
    global start,other,sd,t,F,OLD
    OLD=list(st); put(ed); start,other=other,start+w; sd^=1; t+=1; F+=w
z_=0;maxz=0
while z_<len(X):
    u=X[z_][0]//V*V; y_=z_
    while y_<len(X) and X[y_][0]//V*V==u: y_+=1
    grp=X[z_:y_]; maxz=max(maxz,len(grp)); goto(u)
    cur={p:p for p in range(w)}; want={}; vs=[]; row=u+K; left={}
    for i in range(m): left[i]=[p for p in pieces if pieces[p]['own']==i and pieces[p]['kind']=='arc']
    for r,a,b in grp:
        n=r-1-row; assert n>=2
        v=avoid([p for p,o in cur.items() if o is None],(3,4,5,7)); vs.append((v,n)); cur={add(v,p):o for p,o in cur.items()}
        for p in(3,4,5,7): assert cur[p] is not None and cur[p] not in want; want[cur[p]]=min(pieces[left[a].pop()]['s'])
        c2={}
        for x,y in up:
            if x not in(3,4,5,7): c2[y]=cur[x]
        cur={y:c2.get(x) for x,y in dn}; row=r+1; assert len(cur)==w
    sorting(want,K)
    for (r,a,b),(v,n) in zip(grp,vs): run(translation(k,v,n)); assert t-t0==r-1; exch(a,b)
    z_=y_
# the end
want={}
odd_fix=None
for i in range(m):
    A=[p for p in pieces if pieces[p]['own']==i and pieces[p]['kind']=='arc']; C=list(G[i]); random.shuffle(C)
    assert 2*len(A)+len(ends[i])==share[i]
    S=lambda j:min(pieces[j]['s'])
    s=S(ends[i][0])
    for a in A: c=C.pop(); want[c[0]]=s; x,y=sorted(pieces[a]['s']); want[c[1]]=x; s=y; odd_fix=(a,)
    if i<m-1: c=C.pop(); want[c[0]]=s; want[c[1]]=S(ends[i][1])
    else: want[zpos]=s
    assert not C
assert len(want)==w
where={x:p for p,x in enumerate(st)}; pi=[None]*w
for p,x in want.items(): pi[where[x]]=p
if not even(pi): x,y=pieces[odd_fix[0]]['s']; a,b=where[x],where[y]; pi[a],pi[b]=pi[b],pi[a]
rem=R-(t-t0); L=sortS(pi,k); run(pad(L,len(L)+2+(rem-len(L))%2)); goto(R)
assert t-t0==R and F==N-U2
# turned over: side of last row of part 2 (its label array h2) = sd
for L,H in zip(l2,h2): emit(sd,start+A2+w-1-L,other+A2o-1-H)
lab[z2]=(sd,start+A2+w-1-(q*q+q)); pl.extend((z2,(sd^1,other+A2o-1-y)) for y in pos2); assert lab[z2][0]==side[z2],"side of the last leaf"
assert all(lab[v][0]==side[v] for v in adj)
lo_=np.concatenate(EL); hi_=N-np.concatenate(EH)
np.stack([lo_,hi_]).T.astype(np.int64).tofile(out+'.bin')
with open(out+'.txt','w') as f:
    f.write(f"{N} {m+len(pl)}\n")
    for v,(s_,x_) in pl: f.write(f"{lab[v][1] if lab[v][0]==0 else N-lab[v][1]} {x_ if s_==0 else N-x_} 1\n")
    for (u,v),l in zip(E0,lam): f.write(" ".join(str(lab[x][1] if lab[x][0]==0 else N-lab[x][1]) for x in(u,v))+f" {l}\n")
if WIN: how=f"window, {needed} strands prescribed"
od=sorted(deg[v] for v in singles if len(own(v))%2)
branch=branch_all if WIN else branch
print(f"built seed {seed}: w={w} N={N} T'={N0} leaves={Lv} stretches={m} | leaves lost (neighbours in T': number) {sorted((deg[v],c) for v,c in lost.items())} odd rows at nodes with {od} neighbours; centre={cen[0]} ({how}) pairs={len(pairs)} batches={[len(b[0]) for b in bat]} s={s53} R={R} shares={share}")
