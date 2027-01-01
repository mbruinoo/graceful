# runs many seeds, keeps only outcomes and the case counts of the trees that finished. usage: batch.py k R0 kind B1 B2 dmax seconds maxok
import sys, io, time, ast, collections, contextlib
sys.path.insert(0,'/home/user/graceful/tools/meet/referee/work_past_the_wall')
import run as Rn
k,R0=int(sys.argv[1]),int(sys.argv[2]); kind=sys.argv[3]; B1,B2,d=map(int,sys.argv[4:7]); T=float(sys.argv[7]); mx=int(sys.argv[8])
t0=time.time(); tot=collections.Counter(); ok=0; out=collections.Counter(); bad=[]
seed=0
while time.time()-t0<T and ok<mx:
    e=io.StringIO()
    with contextlib.redirect_stderr(e): r=Rn.run(k,R0,kind,seed,B1,B2,d,gmax=1 if k==3 else 3)
    if r.startswith('OK'):
        ok+=1
        for l in e.getvalue().splitlines():
            if 'cases=' in l: tot.update(ast.literal_eval(l.split('cases=')[1]))
    elif r!='notree':
        out[r.split(':')[0] if not r.startswith('stop') else r.rstrip('0123456789 ')]+=1
        if not r.startswith('stop'): bad.append((seed,r))
    seed+=1
print(f"k={k} {kind} B=({B1},{B2}) d<={d}: {ok} OK graceful; other outcomes {dict(out)}; seeds tried {seed}")
for c,n in sorted(tot.items(),key=str): print('   ',c,n)
for b in bad[:4]: print('  BAD',b[0],b[1][-700:])
