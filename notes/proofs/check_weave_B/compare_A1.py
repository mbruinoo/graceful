"""As compare.py, for referee A1's builder (its module is also called build, so it has its own file)."""
import sys,os,importlib.util
sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__));A='tools/meet/referee/work_weave_A1'
sys.path.insert(0,A);import numpy as np;import build as W;import tests as T
from final import final
keep={};f0=W.final_check
def f(G,sh):
    N=sum(l for *_,l in sh);s=np.frombuffer(bytes(G['side']),dtype=np.uint8);n=np.array(G['num'],dtype=np.int64);u=np.frombuffer(G['eu'],dtype=np.int32);v=np.frombuffer(G['ev'],dtype=np.int32)
    keep['e']=(np.where(s[u]==0,n[u],n[v]),np.where(s[u]==0,n[v],n[u]),N,sh);return f0(G,sh)
W.final_check=f
out=[]
for name,seed in (('s3_ooo',1),('s3_eee',1),('d33_even',1),('s5_ab1',1)):
    sh=T.mk(name,seed);W.run(T.ctx,sh,seed,verbose=False);lo,hi,N,_=keep['e'];r=final(lo,hi,N,sh);out.append(sh);print('A1',name,[l for *_,l in sh],r,flush=True)
for m in('build','final','words','lemma'): sys.modules.pop(m,None)
sys.path.insert(0,H);import build as B
for sh in out:
    try: r=B.build(sh,4);print('build.py',[l for *_,l in sh],final(*r[:3],sh),flush=True)
    except B.Stop as e: print('build.py',[l for *_,l in sh],'stop',e)
