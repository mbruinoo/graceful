import subprocess,tempfile,os
import numpy as np
D=os.environ.get('WEAVE_TMP') or tempfile.mkdtemp();X=os.path.join(D,'final')
def canon(S):
    ad={}
    for u,v,l in S: ad.setdefault(u,[]).append((v,l));ad.setdefault(v,[]).append((u,l))
    c=lambda x,p:tuple(sorted((l,c(y,x)) for y,l in ad[x] if y!=p))
    return min(c(x,None) for x in ad)
def final(lo,hi,N,S):
    """lo: low numbers, hi: high numbers counted from N downwards; S: the given tree"""
    if not os.path.exists(X): subprocess.run(['g++','-O2','-o',X,os.path.join(os.path.dirname(os.path.abspath(__file__)),'final.cpp')],check=True)
    if len(lo)!=N or len(hi)!=N or N!=sum(l for *_,l in S): return 'bad number of edges'
    f=os.path.join(D,'e%d'%os.getpid())
    with open(f,'wb') as g:np.asarray(lo,np.int32).tofile(g);np.asarray(hi,np.int32).tofile(g)
    o=subprocess.run([X,f,str(N)],capture_output=True,text=True).stdout.split('\n');os.remove(f)
    if 'end' not in o:return o[0] or 'bad: crashed'
    T=[tuple(map(int,x.split())) for x in o if x and x!='end'];return 'right' if canon(T)==canon(S) else 'wrong tree'
