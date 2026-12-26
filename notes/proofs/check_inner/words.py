"""Reader B: test words, families of my own. words.py N1 N2 COUNT SEED [TMAX]  -> lines WORD v leaf t"""
import sys,random
n1,n2,k,seed=map(int,sys.argv[1:5]); TM=int(sys.argv[5]) if len(sys.argv)>5 else 10**9; g=random.Random(seed)
def fix(w):                                 # no three bare in a row
    w=list(w)
    for i in range(2,len(w)):
        if w[i]==w[i-1]==w[i-2]=='0': w[i]='1'
    return w
def rich(m,s,noise):                        # bare steps on the steps of parity s: the other side grows slowly
    return ''.join(('0' if (i&1)==s else '1') if g.random()>noise else g.choice('01') for i in range(m))
def make(n):
    f=g.randrange(6); w=''
    if f==0: p=g.choice([.02,.1,.3,.5,.7,.95]); w=''.join('0' if g.random()<p else '1' for _ in range(n))
    elif f==1:                              # long stretches, one side starved, switching
        c=g.choice([2,3,5,10,40]); 
        while len(w)<n: w+=rich(g.randint(1,max(2,2*n//c)),g.randrange(2),g.choice([0,0,.02,.2]))
    elif f==2:                              # poor first part, rich last part, or the reverse
        a=g.uniform(.05,.6); s=g.randrange(2); w=rich(int(a*n),s,0)+rich(n,1-s if int(a*n)%2==0 else s,0)
    elif f==3:                              # nearly all leafed, few bare steps, near where cuts fall
        L=n//2+5; b=['1']*L
        for _ in range(g.randint(3,9)): 
            i=int(L*g.choice([.05,.1,.15,.25,1/3,.5,.6,2/3,.75,.9,1]))+g.randint(-12,12)
            for j in g.choice([(0,),(0,1),(0,2,4),(0,1,3)]): 
                if 0<=i+j<L: b[i+j]='0'
        w=''.join(b)
    elif f==4: p=g.choice(['001','0011','01','00111','010011','0101011']); w=p*n        # periodic, with a few letters changed
    else: w='1'*int(n*g.uniform(.05,.4))+rich(n,g.randrange(2),0) if g.random()<.5 else rich(int(n*g.uniform(.2,.9)),g.randrange(2),0)+'1'*n
    if f==4:
        w=list(w[:n])
        for _ in range(g.randint(0,8)): w[g.randrange(len(w))]=g.choice('01')
    w=fix(w); m=0
    for i,c in enumerate(w):
        m+=1+(c=='1')
        if m>=n: w=w[:i+1]; break
    return ''.join(w)[::g.choice([1,-1])]
c=0
while c<k:
    w=make(g.randint(n1,n2)); L=len(w); N=L+w.count('1')
    if N<n1: continue
    v=min(L-1,max(0,int(L*g.choice([0,.001,.01,.03,.08,.12,.17,.25,.3,.4,.5,g.random()]))+g.randint(0,8))); lf=int(w[v]=='1' and g.random()<.5)
    if v==0 and not lf: continue
    R=[0,0]; xr=0
    for i,a in enumerate(w):
        s=((i-v)&1)^lf; R[s]+=1; R[1-s]+=a=='1'
        if i<v: xr+=(s==0)or(a=='1')
    top=(R[0]-1)//2
    for _ in range(4):
        t=g.choice([top-g.randint(0,3),g.randint(0,top),xr+g.randint(-15,15),int(xr*g.uniform(.5,10)),int(top*g.uniform(.7,1)),g.randint(28,60),899+g.randint(-3,3),g.randint(0,48)]); t=max(0,min(top,t,TM))
        print(w,v,lf,t); c+=1
