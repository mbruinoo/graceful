# certs.py SIZE : picks few of the lines found (out/skelSIZE.txt) that still cover everything, checks with z3, writes cert/sSIZE.txt (only settled skeletons)
import sys,re,os,time; from multiprocessing import Pool; sys.path.insert(0,'src/ready'); from skel import *
size=int(sys.argv[1]); D={}
for l in open(f'src/ready/out/skel{size}.txt'):
    c,x=l.rstrip().split(' |'); D.setdefault(re.sub(r'\d','',c),[]).append((c,x))
os.makedirs('src/ready/cert',exist_ok=True); out=[]; ok=0; opn=[]; T0=time.time()
def one(code):
    S=Sk(code); nm={}
    for c,x in D.get(code,[]): S.add(x); nm[x]=c
    if S.holes(): return code,None
    d=len(S.free); sh=S.G.shape if d else (); ax=[np.arange(S.mn[u],S.top+1).reshape([-1 if i==j else 1 for j in range(d)]) for i,u in enumerate(S.free)]; X=dict(zip(S.free,ax)); by={}
    for C,x in S.C.values():
        g=np.ones(sh,bool)
        for t in member(C,X,None,np.logical_or): g=g&t
        by[x]=by.get(x,np.zeros(sh,bool))|g
    left=np.ones(sh,bool); pick=[]; rank=sorted(by,key=lambda x:-by[x].sum())
    while left.any():
        # take the best of the few most promising
        b=max(rank,key=lambda x:(by[x]&left).sum()) if len(rank)*left.size<4e8 else max(rank[:4000]+[x for x in rank[4000:] if (by[x]&left).any()][:2000],key=lambda x:(by[x]&left).sum())
        if not (by[b]&left).any(): break
        pick.append(b); left&=~by[b]
    R=Sk(code)
    for x in pick: R.add(x)
    r=R.prove()
    while r is not True and r is not None:     # a far point: add the line covering it (and, if possible, much more)
        P={u:int(q) for u,q in zip(S.free,r)}; c=[x for C,x in S.C.values() if all(bool(t) for t in member(C,P,None,lambda a,b:a or b))]
        if not c: break
        b=max(c,key=lambda x:by[x].sum()); pick.append(b); R.add(b); r=R.prove()
    return code,[nm[x]+' |'+x for x in pick] if r is True else None
with Pool(4) as P:
    for code,r in P.imap_unordered(one,skeletons(size),1):
        if r is None: opn.append(code)
        else: ok+=1; out.append((code,r))
        print(code,len(r) if r else 'open','%.0f'%(time.time()-T0),flush=True)
out=[l for _,r in sorted(out) for l in r]
open(f'src/ready/cert/s{size}.txt','w').write('\n'.join(out)+'\n'); print('size',size,'settled',ok,'lines',len(out),'open',opn)
