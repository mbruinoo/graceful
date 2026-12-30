"""The piece-free families found for the k=5 and k=6 lists, confirmed by direct search."""
from common import load
from direct import Tree, Pieces

def build(adj, at, branches):
    for b in branches:
        a = len(adj); adj.append([at]); adj[at].append(a); build(adj, a, b)

LEG2 = ((),)
END = ((), (), (), ())

def spine_family(m):
    """spine; every second spine node carries two legs of two edges; both ends carry 4 leaves"""
    adj = [[]]
    build(adj, 0, END)
    last = 0
    for i in range(1, 2 * m + 1):
        a = len(adj); adj.append([last]); adj[last].append(a); last = a
        if i % 2 == 0 and i < 2 * m:
            build(adj, a, (LEG2, LEG2))
    build(adj, last, END)
    return Tree(adj)

def spider(legs):
    adj = [[]]
    build(adj, 0, [LEG2] * legs)
    return Tree(adj)

if __name__ == '__main__':
    for k in (5, 6):
        P = Pieces(load('../cert_k%d.jsonl.gz' % k))
        for name, f, ms in (('spider, legs of two edges', spider, (13, 40, 100)),
                            ('spine family', spine_family, (3, 5, 10, 30, 100))):
            for m in ms:
                T = f(m)
                r = P.find(T)
                print('k=%d %s, parameter %d, %d edges: %s' % (k, name, m, T.n - 1,
                      'NO listed piece' if r is None else 'has piece %s' % r[0]['cuts']))
