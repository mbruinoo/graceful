# chain.py HOLES LIB BIG > more cones : a hole (arms, leaf numbers) is served by a chain of short rings 0 > t1 > t2 > ... > 0 whose cones hold it.
# The chain is written out as ONE line of the whole piece. Coordinates with a value >= BIG must be able to grow (first try), directions using only big coordinates.
import sys,random
from collections import defaultdict
def pat(s): return tuple(99 if x=='m' else int(x) for x in s.split(','))
def load(fn):
    D=defaultdict(list)
    for l in open(fn):
        h,b,v,line=[x.strip() for x in l[2:].split('|')];p,s,t=h.split();p=pat(p);bb=list(map(int,b.split()));st=[]
        for i,a in enumerate(p):
            st.append(bb[2*i])
            if a==99:st.append(bb[2*i+1]-1)
        D[p,int(s)].append((int(t),tuple(st),[tuple(map(int,x.split(','))) for x in v.split()],bb,line))
    return D
def within(G,r,i=0):
    if any(x<0 for x in r):return False
    if not any(r):return True
    if i==len(G):return False
    g=G[i]
    while all(x>=0 for x in r):
        if within(G,r,i+1):return True
        r=tuple(x-y for x,y in zip(r,g))
    return False
def width(p):return len(p)+sum(a==99 for a in p)
def chain(D,p,x,big,maxseg):
    off=[0]
    for a in p:off.append(off[-1]+(2 if a==99 else 1))
    dead=set()
    def go(i,d):
        if i==len(p) or (i,d) in dead:return None
        for n in random.sample(range(1,maxseg+1),maxseg):
            if i+n>len(p):continue
            y=x[off[i]:off[i+n]];L=D.get((p[i:i+n],d),[])
            for c in random.sample(L,len(L)):
                t,st,G,bb,line=c
                r=tuple(a-b for a,b in zip(y,st))
                if min(r)<0:continue
                if big and any(y[j]>=big and not any(g[j] and all(y[k]>=big for k in range(len(y)) if g[k]) for g in G) for j in range(len(y))):continue
                if not within(G,r):continue
                if t==0:
                    if i+n>len(p)-LOOK or isbad(p,x,i+n):continue
                    return [(n,c)]
                z=go(i+n,t)
                if z:return [(n,c)]+z
        dead.add((i,d));return None
    return go(0,0)
def ren(tok,k):return tok[0]+str(int(tok[1:])+k)
def compose(ch,p):
    A=[];B=[];pos=0;st=[];G=[];side=0;W=width(p[:sum(n for n,_ in ch)]);o=0
    # A: slots from the outside in, B: from the inside out; side = side of the last spine node
    for n,(t,s0,vs,bb,line) in ch:
        a,b=[[ren(z,pos) for z in q.split()] for q in line.split('/')]
        if pos==0:A,B=a,b
        elif side==1:A,B=A+a,b+B          # last node on B: the next first node goes to A
        else:A,B=A+b[::-1],a[::-1]+B
        side=0 if 'x%d'%(pos+n) in A else 1
        w=len(s0);G+=[(0,)*o+g+(0,)*(W-o-w) for g in vs];st+=bb;o+=w;pos+=n
    q=','.join('m' if a==99 else str(a) for a in p[:pos])
    return f"C {q} 0 0 | {' '.join(map(str,st))} | {' '.join(','.join(map(str,g)) for g in G)} | {' '.join(A)} / {' '.join(B)}"
from cert import isbad,LOOK
if __name__=='__main__':
    D=load(sys.argv[2]);big=int(sys.argv[3]);mx=max(len(p) for p,_ in D);f=0;n=0;out=set()
    for l in open(sys.argv[1]):
        a=l.split();p=pat(a[1]);x=tuple(map(int,a[2:]));n+=1
        c=chain(D,p,x,big,mx) or chain(D,p,x,0,mx)
        if c:f+=1;out.add(compose(c,p))
    print('\n'.join(out));print(f'holes {n} chained {f}, new {len(out)}',file=sys.stderr)
