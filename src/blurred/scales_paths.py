"""SCALES.md section 3, bare paths: a start that ends in three zigzags at once.  Exact search.
Three copies r = 0,1,2 of the zigzag: low 3i+r - high 3i+r - low 3i+3+r ..., all numbers >= L, have the places 3z+2r (z >= 2L/3), that is all places >= 2L but 2L+1.
Wanted: edges on the numbers 0..L-1 (both sides) and the first nodes of the copies, so that the places 0..2L-1 and 2L+1 occur once, no node has more than two edges, no cycle.
Nodes may keep unused edges: they are joined to the rest of the tree later."""
import sys,time,random
def solve(L,seed,limit,DEG=2,keep=True):
    R=random.Random(seed);t0=time.time()
    nodes=[(s,i) for i in range(L) for s in 'lh']+[(s,L+r) for r in range(3) for s in 'lh']
    cap={q:DEG for q in nodes};comp={q:q for q in nodes}
    if keep: cap[('l',0)]-=1   # low 0 keeps one edge (to repeat the pattern inside each copy); then everything is forced, and no L works
    for r in range(3):
        a,b=('l',L+r),('h',L+r);s,o=(a,b) if (seed>>r)&1 else (b,a)
        cap[s]=DEG-1;cap[o]=DEG-2;comp[a]=comp[b]=a
    want=[2*L+1]+list(range(2*L));E=[]
    def go(k):
        if time.time()-t0>limit: return None
        if k==len(want): return True
        z=want[k];O=[]
        for x in range(max(0,z-L-2),min(z,L+2)+1):
            a,b=('l',x),('h',z-x)
            if cap[a]>0 and cap[b]>0 and comp[a]!=comp[b]: O.append((a,b))
        R.shuffle(O)
        for a,b in O:
            ca,cb=comp[a],comp[b];ch=[q for q in nodes if comp[q]==cb]
            for q in ch: comp[q]=ca
            cap[a]-=1;cap[b]-=1;E.append((a,b))
            u=go(k+1)
            if u or u is None: return u
            E.pop();cap[a]+=1;cap[b]+=1
            for q in ch: comp[q]=cb
        return False
    u=go(0);return u,E,{q:c for q,c in cap.items() if c},len({comp[q] for q in nodes})
if __name__=='__main__':
    for keep in (False,True):
        print('low 0 keeps an unused edge:',keep);done=False
        for L in (3,6,9,12):
            for s in range(8):
                u,E,cap,nc=solve(L,s,4,keep=keep)
                if u: print(' L',L,'pieces',nc,'edges',' '.join('%s%d-%s%d'%(a+b) for a,b in E),'| unused edges at',' '.join('%s%d(%d)'%(q+(c,)) for q,c in cap.items()));done=True;break
                if u is None: print(' time limit',L)
            if done: break
            print(' L',L,'none')
