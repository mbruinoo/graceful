# Equal legs of L: the whole tree of leg-by-leg placements from the zigzag; counts per level, and the placements that
# still have descendants KMAX levels on ("alive").   python3 chain3.py L KMAX
import sys
src=open('stuck.py').read().split('zig=tuple')[0].replace("L=int(sys.argv[1]); KMAX=int(sys.argv[2]); CAPN=int(sys.argv[3]) if len(sys.argv)>3 else 400;","L=int(sys.argv[1]); KMAX=int(sys.argv[2]);")
exec(src)
zig=tuple((L-i//2) if i%2==0 else (i+1)//2 for i in range(L))
levels=[{(zig,):None}]
for k in range(1,KMAX):
    nxt={}
    for f in levels[-1]:
        for g in inserts(f): nxt.setdefault(g,f)
    print('legs=%d -> %d: %d placements'%(k,k+1,len(nxt)),flush=True)
    if not nxt: break
    levels.append(nxt)
    if len(nxt)>3000: print('too many, stopping'); break
f=next(iter(levels[-1])); chain=[]
for lv in reversed(levels): chain.append(f); f=lv[f]
print('one chain to the last level (legs in insertion order):')
for f in reversed(chain): print('  ',[list(l) for l in f])
