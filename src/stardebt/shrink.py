"""Delete leaves (or a leaf and the node it hung on) while "length 1 or n-1 stays" still fails on every order.
  python3 shrink.py   (starts from the 29-node tree: 2 stars joined to the centre, 4 through a node, 3 leaves each)"""
import os, multiprocessing as mp, networkx as nx
__file__=os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__),'ends.py')).read().split('\ndef one(')[0])
def w(a):
    k,adj,s=a; return solve(adj,s,extra=('end',))[0]
def fails(adj,p):
    O=orders(adj)
    for r in p.imap_unordered(w,[(k,adj,s) for k,s in enumerate(O)]):
        if r: return False
    return True
if __name__=="__main__":
    T=nx.Graph([(u,v) for u,a in enumerate(mixed(2,4,3)) for v in a])
    seen=[]
    while True:
        cand=[]
        for v in [v for v in T if T.degree(v)==1]:
            for drop in ([v],[v,next(iter(T[v]))]):
                R=T.copy();R.remove_nodes_from(drop)
                if nx.is_tree(R) and not any(nx.is_isomorphic(R,S) for S in seen): seen.append(R);cand.append(R)
        for R in cand:
            R=nx.convert_node_labels_to_integers(R);adj=[sorted(R[v]) for v in range(len(R))]
            p=mp.Pool(4);bad=fails(adj,p);p.terminate()
            print(len(R),'fails' if bad else 'works',sorted(R.edges()) if bad else '',flush=True)
            if bad: T=R;break
        else: break
    print('smallest reached',len(T),sorted(T.edges()),flush=True)
