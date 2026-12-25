"""Test pairs for follow.cpp, in the families of referee A (tools/meet/referee/inner3_A/direct.cpp), written anew. pairs.py COUNT NLO NHI SEED -> lines "word v lf t"."""
import random,sys
def seg(g,w,n,sh,noise,R):                     # extend the word to n nodes with share sh of side R
    m=len(w)+w.count('1'); acc=0
    while m<n:
        on=len(w)%2==R
        if g.random()<noise: leaf=g.random()<.5
        else:
            p=(sh-1/3)*6 if sh<=.5 else (2/3-sh)*6
            if on==(sh<=.5): leaf=True
            else:
                acc+=p; leaf=acc>=1
                if leaf: acc-=1
        if not leaf and w[-2:]==['0','0']: leaf=True
        w.append('1' if leaf else '0'); m+=1+leaf
    return w
def make(g,f,n,R):
    if f==0: p=g.random()*.9+.05; w=[]; return seg0(g,n,p)
    if f==1: b=.5+.35*g.random(); nz=g.choice([0,.03*g.random()]); return seg(g,seg(g,[],int(b*n),1/3,nz,R),n,2/3,nz,R)   # poor first, rich last
    if f==2:                                                                                                          # nearly all leafed
        w=['1']*(n//2)
        for q in (0,-1): w[q]=g.choice('01')
        c=g.randrange(len(w))
        for _ in range(g.randrange(7)):
            p=max(0,min(len(w)-1,g.choice([g.randrange(len(w)),g.randrange(25),c+g.randrange(-12,13)]))); o=w[p]; w[p]='0'
            if '000' in ''.join(w[max(0,p-2):p+3]): w[p]=o
        return w
    if f==3:                                                                                                          # many side switches
        p=g.randrange(4,64); rich=g.random()<.5; w=[]; m=0
        while m<n: m=min(n,m+p); w=seg(g,w,m,2/3 if rich else 1/3,0,R); rich=not rich
        return w
    cut=sorted(g.random() for _ in range(g.randrange(1,4)))+[1]; nz=g.choice([0,.05*g.random()]); w=[]                 # stretches of any share
    for x in cut: w=seg(g,w,int(x*n),g.choice([1/3,.5,2/3,1/3+g.random()/3]),nz,R)
    return w
def seg0(g,n,p):
    w=[]; m=0
    while m<n: c='0' if g.random()<p and w[-2:]!=['0','0'] else '1'; w.append(c); m+=1+(c=='1')
    return w
def main(cnt,lo,hi,seed):
    g=random.Random(seed); k=0
    while k<cnt:
        n=g.randint(lo,hi); Rp=g.randrange(2); w=make(g,g.randrange(5),n,Rp); L=len(w); pre=[[0,0]]
        for i,c in enumerate(w): a=pre[-1][:]; a[i%2]+=1; a[1-i%2]+=c=='1'; pre.append(a)
        s=''.join(w)
        for _ in range(8):
            R=Rp if g.random()<.75 else 1-Rp; H=(pre[L][R]-1)//2; mode=g.randrange(5); t=g.choice([H-g.randrange(3),g.randrange(H+1)])
            if mode==2: t=g.randrange(40)
            t=max(0,min(t,H))
            if mode==3: v=g.randrange(20)
            elif mode in (0,1): x=t-6+g.randrange(13) if mode==0 else g.random()*1.1*t; size=(lambda i:pre[i][R]) if g.random()<.4 else (lambda i:sum(pre[i])); v=next((i for i in range(L) if size(i)>=x),L-1)
            else: v=g.randrange(L)
            lf=0
            if v%2!=R:
                if w[v]=='1': lf=1
                else: v+=1
            if v>=L or (not lf and v in (0,L-1)): continue
            print(s,v,lf,t); k+=1
main(*map(int,sys.argv[1:5]))
