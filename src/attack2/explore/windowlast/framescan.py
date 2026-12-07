import sys; sys.dont_write_bytecode=True
from blk import solve, legstr
# piece-maximise in several two-interval frames; report number of pieces = k - continuations
e=int(sys.argv[1]); ms=list(map(int,sys.argv[2].split(','))); T=float(sys.argv[3])
frames=[tuple(map(int,f.split(':'))) for f in sys.argv[4:]]
for (a,c,l) in frames:
    for m in ms:
        k=6*m+e
        O=set(range(m+1,5*m+a+1))|set(range(7*m+c,7*m+c+2*m+l))
        if len(O)!=k or max(O)>m+2*k: print('bad frame',a,c,l); break
        r=solve(m,k,allowO=O,forceO=O,T=T,pieces=True)
        pc = None if r[2] is None else k-int(r[2])
        print(f'frame a={a} c={c} l={l} m={m} k={k} {r[1]} pieces={pc}',flush=True)
        if r[0]: print('  ',legstr(r[0]),flush=True)
