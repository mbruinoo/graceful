"""Exhaustive checks of board entries with slicesat.py's solver: is there SOME order, for every tree of n nodes?
  python3 board_check.py CONDITIONS n1 [n2]     conditions from: end short long num3 wait2 splus (comma separated; S is always asked)
  python3 board_check.py two16                  the two 16-node trees of notes/star_cutting_board.md"""
import sys, os, time, multiprocessing as mp, networkx as nx
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'slicesat.py')).read().split('def one(')[0])
def works(adj,extra): return any(solve(adj,s,extra=extra)[0] for s in orders(adj))
def job(a):
    T,extra=a;adj=[list(T[v]) for v in range(len(T))]
    return works(adj,extra),sorted(T.edges())
if __name__=="__main__":
    if sys.argv[1]=='two16':
        for t in ('0-1 0-2 0-3 0-4 0-5 1-6 1-7 2-8 2-9 3-10 3-11 4-12 4-13 5-14 5-15',
                  '0-1 0-2 0-3 0-4 1-5 1-6 5-7 5-8 5-9 6-10 6-11 10-12 10-13 11-14 11-15'):
            adj=mk([tuple(map(int,e.split('-'))) for e in t.split()])
            for ex in (('num3',),('end',),('num3','end')): print(t,'|',ex,works(adj,ex),flush=True)
    else:
        extra=tuple(sys.argv[1].split(','));a=int(sys.argv[2]);b=int(sys.argv[-1])
        for n in range(a,b+1):
            bad=0;N=0;t=time.time()
            with mp.Pool(4) as p:
                for ok,E in p.imap_unordered(job,((T,extra) for T in nx.nonisomorphic_trees(n)),chunksize=4):
                    N+=1
                    if not ok: bad+=1;print('fail',n,E,flush=True)
            print(f'n {n}: {N} trees, {bad} fail {extra} ({time.time()-t:.0f}s)',flush=True)
