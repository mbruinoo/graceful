# Referee A: independent check of Theorem 2 from fronts_blocks.txt
import re,sys,os
here=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(here,'../../../../src/blurred/fronts_blocks.txt')
def pieces(kind,k,toks):
    """cut the token list into (nodes, edges); kind gives the shape"""
    size={'fork':4,'d2':3,'two':3,'d3':4,'d4':5,'d5':6}[kind]
    E=[];prev=None
    for g in range(k):
        c=g*size
        if prev is not None:E.append((prev,c))
        prev=c
        if kind=='fork':E+=[(c,c+1),(c+1,c+2),(c+1,c+3)]
        else:E+=[(c,c+i) for i in range(1,size)]
    assert len(toks)==k*size
    return E
def startshape(kind,m,toks):
    size={'fork':2,'two':3,'d3':4,'d4':5,'d5':6}[kind]
    n=len(toks);assert n==m+1 and n%size==0
    E=[];prev=None
    for g in range(n//size):
        c=g*size
        if prev is not None:E.append((prev,c))
        prev=c;E+=[(c,c+i) for i in range(1,size)]
    return E
def check(tok,E,places,name):
    assert all(tok[a][0]!=tok[b][0] for a,b in E),name+' side'
    got=sorted(tok[a][1]+tok[b][1] for a,b in E)
    assert got==sorted(places),(name,got)
    for s in 'LH':
        v=[x for t,x in tok if t==s];assert len(v)==len(set(v)),name+' dup'
def run(line,verbose=True):
    w=line.split();kind=w[1];k=int(w[2][2:]);m=int(w[3][2:])
    i=w.index('start')
    P=lambda ws:[(t[0],int(t[1:])) for t in ws]
    B=P(w[w.index('block')+1:i]);S=P(w[i+1:])
    EB=pieces(kind,k,B);ES=startshape(kind,m,S)
    assert len(EB)==2*m+1 and len(ES)==m
    check(S,ES,range(m),'start');check(B,EB,list(range(m,3*m))+[3*m+1],'block')
    top=max(x for _,x in B+S)
    for s in 'LH':
        bn={x for t,x in B if t==s};sn={x for t,x in S if t==s}
        assert 0 not in bn
        for j in range(1,10): assert not {t//3**j for t in bn}&bn,('c block',s,j)
        for j in range(0,10): assert not {x//3**j for x in sn}&bn,('c start',s,j)
    assert 3**9>top
    for K in range(0,7):
        used={'L':set(),'H':set()};pl=[]
        def add(tok,E,mul,r):
            for t,x in tok:
                y=mul*x+r;assert y not in used[t],('clash',K);used[t].add(y)
            for a,b in E:pl.append(mul*(tok[a][1]+tok[b][1])+2*r)
        add(S,ES,1,0)
        for lv in range(K):
            for r in range(3**lv):add(B,EB,3**lv,r)
        M=m*3**K
        assert sorted(pl)==list(range(M))+[M+j for j in range(1,3**K,2)],K
    # shape facts
    n=len(B);deg=[0]*n
    for a,b in EB:deg[a]+=1;deg[b]+=1
    lows=sorted(x for t,x in S if t=='L');hi=sorted(x for t,x in S if t=='H')
    A=max(x for t,x in B+S if t=='L');H=max(x for t,x in B+S if t=='H')
    if verbose:
        print(kind,'spine',k,'m',m,'nodes',n,'edges',len(EB),'leaves',deg.count(1),'startnodes',len(S),'max low/high',A,H,
              'start gaps low',sorted(set(range(max(lows)+1))-set(lows)),'high',sorted(set(range(max(hi)+1))-set(hi)),'OK K<=6')
if __name__=='__main__':
    for line in open(src):
        run(line)
    # negative control: every swap of two same-side block numbers, or start/block, must be rejected or be a real symmetry
    line=[l for l in open(src) if l.startswith('FOUND fork')][0];w=line.split()
    bad=acc=0;idx=[i for i,t in enumerate(w) if re.match(r'[LH]\d+$',t)]
    for i in idx:
        v=list(w);v[i]=v[i][0]+str(int(v[i][1:])+1)
        try:run(' '.join(v),False);acc+=1
        except AssertionError:bad+=1
    print('one number raised by 1: rejected',bad,'accepted',acc)
