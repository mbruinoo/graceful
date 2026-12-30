"""python3 stick_train.py DIR : one tiny model per note, trained on positions of trees of 8, 9, 10 nodes (DIR/p_train*.txt, from ./stick data),
read on sizes it never saw (DIR/p_test*.txt). Prints AUC (chance that a finishable position is scored above one that is not; 0.5 = no idea)."""
import sys,glob,re,numpy as np
NOTES=['lengths left','+ numbers left','+ waiting numbers','+ sizes of open branches','+ which number has which size','+ branch: size and children','+ branch: size, children, leaves','+ branch: size and even/odd depth','+ branch: all five shape counts']
B=12
def blocks(mask,N,k=5):
    z=[];i=N
    while i>=0 and len(z)<5*k:
        if mask>>i&1:
            hi=i
            while i>=0 and mask>>i&1:i-=1
            lo=i+1; z+=[1,lo/N,hi/N,(hi-lo+1)/N,(hi-lo+1)/4]
        else:i-=1
    return z+[0]*(5*k-len(z))
def load(files):
    G=[];U=[];V=[];Y=[]
    for f in files:
        for line in open(f):
            a=list(map(int,line.split()));w,n,lm,nm,k=a[:5];N=n-1;br=np.array(a[5:]).reshape(k,6)
            G.append([n/16,k/8]+blocks(lm,N)+blocks(nm,N)); u=np.zeros((B,4),np.float32);v=np.zeros((B,8),np.float32)
            for i,y in enumerate(sorted(set(br[:,0]))[:B]): u[i]=1,y/N,abs(2*y-N)/N,y/4
            for i,(y,s,c,l,h,e) in enumerate(br[:B]): v[i]=y/N,abs(2*y-N)/N,s/n,s/4,c/2,l/2,h/3,e/s
            U.append(u);V.append(v);Y.append(w)
    return [np.array(x,np.float32) for x in (G,U,V,Y)]
def mask(D,L):
    G,U,V,Y=D;G=G.copy();U=U.copy();V=V.copy()
    if L<1:G[:,27:]=0         # columns: n, open branches, 25 for blocks of lengths, 25 for blocks of numbers
    if L<3:G[:,1]=0
    if L<2 or L>3:U[:]=0      # from level 4 on each branch carries its own number
    pres=(V[:,:,3]>0).astype(np.float32)
    f=np.zeros(8)
    if L>=3:f[[2,3]]=1
    if L>=4:f[[0,1]]=1
    if L in(5,6,8):f[4]=1
    if L in(6,8):f[5]=1
    if L==8:f[6]=1
    if L in(7,8):f[7]=1
    V=V*f
    if L<3:pres=pres*0
    return G,U,V,pres,Y
def init(r,sizes):return [r.normal(0,1/np.sqrt(a),(a,b)).astype(np.float32) if a else np.zeros(b,np.float32) for a,b in sizes]
def run(P,G,U,V,pr,y=None):
    A,a,C,c,D,d,E,e=P
    pu=(U[:,:,0]>0).astype(np.float32)
    hu=np.tanh(U@A+a)*pu[...,None];hv=np.tanh(V@C+c)*pr[...,None]
    x=np.concatenate([G,hu.sum(1)/2,hv.sum(1)/2],1);h=np.tanh(x@D+d);z=(h@E+e)[:,0];p=1/(1+np.exp(-np.clip(z,-30,30)))
    if y is None:return z
    g=((p-y)/len(y))[:,None];gE=h.T@g;ge=g.sum(0);gh=(g@E.T)*(1-h*h);gD=x.T@gh;gd=gh.sum(0);gx=gh@D.T
    k=G.shape[1];gu=gx[:,k:k+A.shape[1]][:,None,:]/2*(1-hu*hu)*pu[...,None];gv=gx[:,k+A.shape[1]:][:,None,:]/2*(1-hv*hv)*pr[...,None]
    return [np.einsum('nsi,nsj->ij',U,gu),gu.sum((0,1)),np.einsum('nsi,nsj->ij',V,gv),gv.sum((0,1)),gD,gd,gE,ge]
def fit(D,H=48,M=12,seed=0,steps=5000):
    G,U,V,pr,Y=D;r=np.random.default_rng(seed)
    P=init(r,[(4,M),(0,M),(8,M),(0,M),(G.shape[1]+2*M,H),(0,H),(H,1),(0,1)]);m=[0*p for p in P];v=[0*p for p in P]
    for t in range(1,steps+1):
        b=r.integers(0,len(Y),256);g=run(P,G[b],U[b],V[b],pr[b],Y[b]);lr=.01*(1-t/steps)+.0003
        for i in range(8):
            m[i]=.9*m[i]+.1*g[i];v[i]=.99*v[i]+.01*g[i]**2
            P[i]=P[i]-lr*(m[i]/(1-.9**t))/(np.sqrt(v[i]/(1-.99**t))+1e-8)
    return P
def auc(z,y):
    o=np.argsort(z,kind='stable');rk=np.empty(len(z));s=z[o];_,inv,cnt=np.unique(s,return_inverse=True,return_counts=True);rk[o]=(np.cumsum(cnt)-(cnt-1)/2)[inv];n1=y.sum();return (rk[y>0].sum()-n1*(n1+1)/2)/(n1*(len(y)-n1))
if __name__=="__main__":
    d=sys.argv[1];size=lambda f:int(re.findall(r'(\d+)\.txt',f)[0])
    tr=load(glob.glob(d+'/p_train*.txt'));te={size(f):load([f]) for f in sorted(glob.glob(d+'/p_test*.txt'),key=size)}
    hold=load(sorted(glob.glob(d+'/p_hold*.txt')))
    te={'8-10, fresh trees':hold,**te}
    print('| note | '+' | '.join(str(k)+(' nodes' if isinstance(k,int) else '') for k in te)+' |\n|'+'---|'*(len(te)+1),flush=True)
    print('finishable share: train %.2f, '%tr[3].mean()+', '.join('%s %.2f'%(k,v[3].mean()) for k,v in te.items()),file=sys.stderr)
    for L in list(range(9))+['shuffled']:
        A=mask(tr,8 if L=='shuffled' else L)
        if L=='shuffled':A=A[:4]+(np.random.default_rng(1).permutation(A[4]),)
        Ps=[fit(A,seed=s) for s in (0,1,2)];row=[]
        for D in te.values():
            T=mask(D,8 if L=='shuffled' else L);a=[auc(run(P,*T[:4]),T[4]) for P in Ps];row.append('%.3f ± %.3f'%(np.mean(a),np.std(a)))
        print('| %s | %s |'%('control: richest note, answers shuffled' if L=='shuffled' else NOTES[L],' | '.join(row)),flush=True)
