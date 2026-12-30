"""python3 micro_train.py DATA H OUT [blind|fooled]  : fit the micro model (softmax over the moves of a state, reward = chance given to moves that can still be finished)."""
import sys,numpy as np
NAMES="length number out neighbours leaf below depth placed central longest sameparent up parentleft parentout".split()
def load(f):
    R=[np.array(l.split(),np.float32) for l in open(f)]; m=max(int(r[0]) for r in R); X=np.zeros((len(R),m,14),np.float32); W=np.zeros((len(R),m),bool); K=np.zeros((len(R),m),bool)
    for i,r in enumerate(R): k=int(r[0]); a=r[1:].reshape(k,15); X[i,:k]=a[:,1:]; W[i,:k]=a[:,0]>0; K[i,:k]=1
    return X,W,K
def fwd(w,X,H):
    if H==0: return X@w,None
    A=w[:H*15].reshape(H,15); h=np.tanh(X@A[:,:14].T+A[:,14]); return h@w[H*15:],h
def loss(w,X,W,K,H,l2=1e-4):
    s,h=fwd(w,X,H); s=np.where(K,s,-1e9); s=s-s.max(1,keepdims=True); e=np.exp(s); p=e/e.sum(1,keepdims=True); q=(p*W).sum(1)+1e-12; g=(p-p*W/q[:,None])/len(X)
    if H==0: G=np.einsum('ij,ijk->k',g,X)
    else:
        v=w[H*15:]; d=g[...,None]*v*(1-h*h); G=np.concatenate([np.column_stack([np.einsum('ijh,ijk->hk',d,X),d.sum((0,1))]).ravel(),np.einsum('ij,ijh->h',g,h)])
    return -np.log(q).mean()+l2*(w@w),G+2*l2*w,(W[np.arange(len(X)),s.argmax(1)]).mean()
def fit(X,W,K,H,seed=0,steps=1500):
    r=np.random.default_rng(seed); w=r.normal(0,.3,14 if H==0 else H*16).astype(np.float32); m=v=0; n=len(X)*9//10; idx=np.arange(n)
    for t in range(1,steps+1):
        b=r.choice(idx,256); _,g,_=loss(w,X[b],W[b],K[b],H); m=.9*m+.1*g; v=.999*v+.001*g*g; w=w-(.02*(1-t/steps)+.0005)*(m/(1-.9**t))/(np.sqrt(v/(1-.999**t))+1e-8)
    return w,loss(w,X[n:],W[n:],K[n:],H,0)
if __name__=="__main__":
    X,W,K=load(sys.argv[1]); mode=sys.argv[4] if len(sys.argv)>4 else ''
    if mode=='blind': X[:,:,[3,4,5,8,12]]=0   # nothing about the part of the tree still to come (neighbours, leaf, below, central, parentleft)
    if mode=='fooled':                        # the finishable marks are shuffled among the moves of each state
        r=np.random.default_rng(9)
        for i in range(len(W)): k=K[i].sum(); W[i,:k]=r.permutation(W[i,:k])
    print(mode or 'sees the tree',end=' | '); H=int(sys.argv[2]); best=min((fit(X,W,K,H,s) for s in range(3)),key=lambda z:z[1][0]); w,(l,_,a)=best
    base=((W.sum(1)/K.sum(1)).mean()); print('hidden',H,'weights',len(w),'| picks a finishable move %.3f (blind luck %.3f)'%(a,base)); open(sys.argv[3],'w').write(f"{H} "+' '.join('%.5f'%x for x in w))
    sd=X[K].std(0)
    if H==0: print('  '+', '.join('%s %+.2f'%(NAMES[i],w[i]*sd[i]) for i in np.argsort(-abs(w*sd))))
