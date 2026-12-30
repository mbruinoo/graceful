"""Second check of the large-tree labellings, sharing no code with slicesat.py: python3 check_wit.py"""
import json, os, networkx as nx
W=json.load(open(os.path.join(os.path.dirname(__file__),'slice_wit.json')))
def blocks(s): return sum(x-1 not in s for x in s)
for name,w in W.items():
    T=nx.Graph(w['edges']);f=dict(enumerate(w['labels']));n=len(T)
    assert nx.is_tree(T) and sorted(f.values())==list(range(n))
    assert sorted(abs(f[a]-f[b]) for a,b in T.edges)==list(range(1,n))
    for c,L in w['slices']:
        d=nx.diameter(T);assert d>2
        ecc=nx.eccentricity(T);assert any(ecc[v]==d for v in T[c])
        assert set(L)=={v for v in T[c] if T.degree(v)==1}
        assert blocks({f[v] for v in L})==1
        T.remove_nodes_from(L+[c]);assert blocks({abs(f[a]-f[b]) for a,b in T.edges})<=2
    assert nx.diameter(T)<=2
    print(name,n,'ok')
