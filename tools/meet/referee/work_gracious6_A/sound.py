import sys,random,time,collections
import mine
sys.path.insert(0,mine.CERTDIR+'check')
import check_b as B
from common import load
from big_gen import gadget
full=load(mine.CERTDIR+'cert_k%s.jsonl.gz'%__import__('os').environ.get('K','6'))
rng=random.Random(int(sys.argv[1]));t0=time.time();tot=bad=fp=miss=0
while time.time()-t0<float(sys.argv[2] if len(sys.argv)>2 else 150):
    sub=rng.sample(full,rng.choice([30,100,300]))
    ids={id(x) for x in sub}
    c=B.Closer(sub)
    mine.load(int(__import__('os').environ.get('K','6')),drop=None.__class__ and (lambda d:False))
    keyset=[(x['cuts'],) for x in sub];ks={repr(x['cuts']) for x in sub}
    mine.L=[d for d in mine.L if repr(d['cuts']) in ks]
    states={}
    for it in range(60):
        adj=gadget(rng)
        if len(adj)>150:continue
        root=rng.randrange(len(adj))
        def rec(v,p):
            st=(() ,((((),0),1),))
            for w in adj[v]:
                if w==p:continue
                r=rec(w,v)
                if r is None:return None
                cs=r
                m=c.finish(cs,False)
                if m==B.BAD:return None
                sh=cs[0]
                if sh is not None and 1+sum(map(B.size,sh))>c.S:sh=None
                st=c.add(st,(sh,c.flip(m)))
                if st is None:return None
            return st
        st=rec(root,None)
        verdict= st is None or c.finish(st,True)==B.BAD
        real=mine.find(mine.T(adj),rng) is not None
        tot+=1;bad+=verdict
        if verdict and not real:fp+=1;print('FALSE PIECE',root,adj)
        if real and not verdict:miss+=1
print('rooted trees',tot,'closer says piece',bad,'false pieces',fp,'real pieces not seen (safe side)',miss)
