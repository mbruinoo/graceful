"""The other three builders' edges, put through this folder's final check, and the same trees built by build.py.
Run from the repository root (their programs are imported, nothing is written).  Expected before running: 'right' everywhere."""
import sys,os,random,io,contextlib
sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import numpy as np
from build import build,Stop
from final import final
def mine(S,k):
    try: r=build(S,k)
    except Stop as e: return 'stop: %s'%e
    return final(*r[:3],S)
def rows_ok(lo,hi,N):
    """all places 0, ..., N-1 once"""
    return bool((np.sort(np.asarray(lo)+np.asarray(hi))==np.arange(N)).all())
which=sys.argv[1]
if which=='writer':
    sys.path.insert(0,'src/blurred');import weave_tree as W
    for l,sh in [((179673,188343,157563),0),((146968,193272,163506,161846),0),((160942,166687,136599,153186,158453),1),((136002,135562,153662,184756,141082),1),((165663,191322,159153),0)]:
        S=[(u,v,x) for (u,v),x in zip([(0,i+1) for i in range(len(l))] if not sh else [(0,1),(0,2),(0,3),(1,4),(1,5)],l)];N=sum(l)
        B,i=W.build(S);e=[((a,b) if a[0]==0 else (b,a)) for a,b in B.E];lo=[a[1] for a,_ in e];hi=[b[1] for _,b in e]
        print('writer',l,final(lo,hi,N,S),rows_ok(lo,hi,N),'| build.py, w = 27:',mine(S,3),'w = 81:',mine(S,4),flush=True)
if which=='A2':
    sys.path.insert(0,'tools/meet/referee/work_weave_A2');import build8 as W
    keep={};f0=W.final
    def f(lo,hi,N,S): keep['e']=(lo.copy(),hi.copy(),N,S);return f0(lo,hi,N,S)
    W.final=f
    for S in ([(0,1,32000),(0,2,23680),(0,3,376335)],[(0,1,32000),(0,2,6401),(0,3,6401),(1,4,362885),(1,5,24321)],[(0,1,24002),(0,2,353295),(0,3,6400),(1,4,24320),(1,5,23996)],[(0,1,6401),(0,2,32000),(0,3,387221),(0,4,6401)]):
        ok='not built'
        for sd in range(1,6):
            try:
                with contextlib.redirect_stdout(io.StringIO()): W.build(S,3,sd,250)
                lo,hi,N,_=keep.pop('e');ok=final(lo,hi,N,S)+' '+str(rows_ok(lo,hi,N));break
            except (SystemExit,AssertionError): pass
        print('A2',[l for *_,l in S],ok,'| build.py, w = 27:',mine(S,3),flush=True)
