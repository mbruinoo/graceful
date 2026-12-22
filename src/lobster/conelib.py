# line <-> cone, straight from the definition of clean (README 29). Shares nothing with cones.cpp.
import itertools
def parse(line):
    """tokens x1 y1 k1 l1 ...; side A from the outside in / side B from the inside out  -> parent map, slot map"""
    a,b=[z.split() for z in line.split('/')];return a+b,len(a)
def tree(tok):
    """indices -> edges as slot pairs; leaves as (slot, slot of parent, kind, letter)"""
    pos={t:i for i,t in enumerate(tok) if t[0] in 'xy'};E=[];Lf=[]
    for i,t in enumerate(tok):
        n=int(t[1:])
        if t[0]=='x' and n>1:E.append((pos['x%d'%(n-1)],i))
        if t[0]=='y':E.append((pos['x%d'%n],i))
        if t[0]=='k':E.append((pos['x%d'%n],i));Lf.append((i,pos['x%d'%n],'k',n))
        if t[0]=='l':E.append((pos['y%d'%n],i));Lf.append((i,pos['y%d'%n],'l',n))
    return E,Lf
def graceful(tok,na=None):
    E,_=tree(tok);n=len(tok)
    ok=len(E)==n-1 and sorted(abs(a-b) for a,b in E)==list(range(1,n))
    return ok and (na is None or all((a<na)!=(b<na) for a,b in E))
def word(tok):
    k=max(int(t[1:]) for t in tok);W=[]
    for i in range(1,k+1):W+=[sum(t=='k%d'%i for t in tok),sum(t=='l%d'%i for t in tok) if 'y%d'%i in tok else -1]
    return W
def clean(E,D,par):
    """D: tuple of leaf slots"""
    ln=[abs(d-par[d]) for d in D]
    for a,b in E:
        if a>b:a,b=b,a
        if sum(a<d<b for d in D)!=sum(l<b-a for l in ln):return False
    return True
def cone(line,arms,maxd=3):
    """arms: tuple, 99 = free. s = t = 0 or whatever the line has. returns (s,t,start,dirs) with the free end leaves included"""
    tok,na=parse(line);E,Lf=tree(tok);k=len(arms);co={};o=0
    for i,a in enumerate(arms,1):
        co['k',i]=o;o+=1
        if a==99:co['l',i]=o;o+=1
    x1,xk=tok.index('x1'),tok.index('x%d'%k);s=x1;t=na-1-xk if xk<na else xk-na
    par={i:p for i,p,_,_ in Lf};lab={i:co.get((c,n)) for i,p,c,n in Lf};cand=[]
    for i in par:
        if lab[i] is None or i<x1:continue
        if xk<na and xk<i<na or xk>=na and na<=i<xk:continue
        cand.append(i)
    G=set()
    for m in range(1,maxd+1):
        for D in itertools.combinations(cand,m):
            if clean(E,D,par):
                v=[0]*o
                for d in D:v[lab[d]]+=1
                G.add(tuple(v))
    for c,q in ((s,1),(t,k)):
        if c==0:v=[0]*o;v[co['k',q]]=1;G.add(tuple(v))
    W=word(tok);st=[]
    for i,a in enumerate(arms):
        st.append(W[2*i])
        if a==99:st.append(W[2*i+1]-1)
    return s,t,tuple(st),sorted(G)
def show(line,arms):
    s,t,st,G=cone(line,arms);W=word(parse(line)[0])
    return f"C {','.join('m' if a==99 else str(a) for a in arms)} {s} {t} | {' '.join(map(str,W))} | {' '.join(','.join(map(str,g)) for g in G)} | {line}"
