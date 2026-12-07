# leafy_pic.py : picture of "every inner vertex has a leaf beside it" (leafy) against trees where some inner vertex has none.
import networkx as nx, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def spider(legs):
    G = nx.Graph(); k = 1
    for L in legs:
        p = 0
        for _ in range(L): G.add_edge(p, k); p = k; k += 1
    return G
def corona(T):
    G = nx.Graph(T.edges()); n = max(T) + 1
    for i, v in enumerate(list(T)): G.add_edge(v, n + i)
    return G
irr = nx.Graph([(0,1),(1,2),(1,3),(0,4),(0,5),(5,6),(5,7),(5,8),(8,9),(8,10),(0,11),(11,12)])
top = [('Comb: a path with one leaf on every vertex', corona(nx.path_graph(5))),
       ('A star with a leaf added on every vertex', corona(nx.star_graph(3))),
       ('Irregular: leaf counts differ, still leafy', irr)]
bot = [('Path: the two middle vertices have no leaf', nx.path_graph(6)),
       ('Three legs of length 2: the centre has no leaf', spider([2,2,2])),
       ('Legs 4, 2, 2, 2, 2: three bare vertices;\ncannot be built by leaf insertions alone', spider([4,2,2,2,2]))]
fig, ax = plt.subplots(2, 3, figsize=(15, 9))
for r, row in enumerate([top, bot]):
    for c, (title, G) in enumerate(row):
        a = ax[r][c]; pos = nx.kamada_kawai_layout(G)
        leaf = [v for v in G if G.degree(v) == 1]
        good = [v for v in G if G.degree(v) > 1 and any(G.degree(u) == 1 for u in G[v])]
        bare = [v for v in G if G.degree(v) > 1 and v not in good]
        nx.draw_networkx_edges(G, pos, ax=a, width=1.6, edge_color='#555')
        nx.draw_networkx_nodes(G, pos, nodelist=leaf, node_color='white', edgecolors='#555', node_size=120, linewidths=1.5, ax=a)
        nx.draw_networkx_nodes(G, pos, nodelist=good, node_color='black', node_size=260, ax=a)
        nx.draw_networkx_nodes(G, pos, nodelist=bare, node_color='#d62728', node_size=320, ax=a)
        a.set_title(title, fontsize=11); a.axis('off'); a.margins(0.15)
fig.text(0.5, 0.965, 'Leafy: every inner vertex (black) has a leaf (white) beside it', ha='center', fontsize=14, weight='bold')
fig.text(0.5, 0.485, 'Not leafy: some inner vertex has no leaf beside it (red)', ha='center', fontsize=14, weight='bold', color='#d62728')
plt.subplots_adjust(top=0.9, hspace=0.45); plt.savefig('leafy_examples.png', dpi=140)
