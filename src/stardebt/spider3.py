"""Rule S+ on spiders with all legs of 3 edges, 3 to 12 legs. python3 spider3.py"""
import os, time, multiprocessing as mp
__file__=os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__),'slicesat.py')).read().split('\ndef one(')[0])
def w(m):
    t=time.time();adj=spider([3]*m);r=any(solve(adj,s,extra=('splus',))[0] for s in orders(adj))
    return m,len(adj),r,time.time()-t
if __name__=="__main__":
    with mp.Pool(4) as p:
        for m,n,r,t in p.imap_unordered(w,range(3,13)): print(m,'legs',n,'nodes','YES' if r else 'NO',f'{t:.0f}s',flush=True)
