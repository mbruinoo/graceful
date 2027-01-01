"""figures/reserve.png: one repair with the reserve, in a real tree with 11 nodes. Three windows (a parent and its leaf) had a plan; the plan's
length 5 is then used elsewhere and 9 is left over. Opening the spare window makes the exact completion possible. Re-checks everything it draws."""
import itertools, os, networkx as nx, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.lines import Line2D
E = [(0, 8), (0, 10), (1, 10), (4, 10), (6, 3), (6, 5), (7, 5), (9, 2), (9, 4), (9, 5)]
PLAN = [(10, 7), (6, 1), (5, 3)]; DONE = [(10, 1), (6, 3), (5, 7)]; N = 10          # the last row is the spare one
G = nx.Graph(E); ln = lambda R: [abs(a-b) for a, b in R]; rest = [e for e in E if e not in DONE and e[::-1] not in DONE]
assert nx.is_tree(G) and sorted(G) == list(range(N+1)) and sorted(ln(E)) == list(range(1, N+1)) and len(rest) == N-3
assert all(G.has_edge(*e) and G.degree(e[1]) == 1 for e in DONE) and [a for a, _ in PLAN] == [a for a, _ in DONE]
assert sorted(x for _, x in PLAN) == sorted(x for _, x in DONE)
assert ln(PLAN) == [3, 5, 2] and sorted(ln(DONE)) == [2, 3, 9] and 5 in ln(rest) and 9 not in ln(rest)
clash = next(e for e in rest if abs(e[0]-e[1]) == 5)
def can(rows, D):
    P = [x for _, x in rows]; return any(sorted(abs(a-x) for (a, _), x in zip(rows, q)) == sorted(D) for q in itertools.permutations(P))
assert not can(PLAN[1:2], [9]) and not can(PLAN[:2], [3, 9]) and not can(PLAN[1:], [2, 9]) and can(PLAN, [2, 3, 9])
C = ['#0072B2', '#D55E00', '#009E73']; L = ['#9CCBE8', '#F4B48A', '#8FD6BE']        # colours belong to the parents
fig, (ax, b1, b2) = plt.subplots(1, 3, figsize=(21, 7.6), gridspec_kw=dict(width_ratios=[1, 1.25, 1.25]))
pos = nx.kamada_kawai_layout(G); par = {a: i for i, (a, _) in enumerate(DONE)}; leaf = {x: i for i, (_, x) in enumerate(DONE)}
nx.draw_networkx_edges(G, pos, rest, ax=ax, edge_color='#AAAAAA', width=2.5)
for i, e in enumerate(DONE): nx.draw_networkx_edges(G, pos, [e], ax=ax, edge_color=C[i], width=4)
nx.draw_networkx_nodes(G, pos, ax=ax, node_size=620, edgecolors='black', node_color=[L[par[v]] if v in par else L[leaf[v]] if v in leaf else 'white' for v in G])
nx.draw_networkx_labels(G, pos, ax=ax, font_size=13); ax.axis('off'); ax.margins(.1)
ax.set_title('the finished tree: lengths 1 to 10, each once', fontsize=15)
def line(bx, rows, title, lost):
    def arc(a, b, c, lw, ls='-', num=True):
        a, b = min(a, b), max(a, b); h = (b-a)*.9
        bx.add_patch(Arc(((a+b)/2, 0), b-a, h, theta1=0, theta2=180, color=c, lw=lw, ls=ls))
        if num: bx.text((a+b)/2, h/2, str(b-a), ha='center', va='center', fontsize=13, color=c, weight='bold', bbox=dict(fc='white', ec='none', pad=1))
    for e in rest: arc(*e, '#BBBBBB', 1.3, num=False)
    if lost: arc(*clash, '#222222', 2.4, num=True)
    for i, e in enumerate(rows): arc(*e, C[i], 3.2, '--' if lost else '-')
    lf = {x for _, x in rows}
    for v in range(N+1):
        bx.plot(v, 0, 'o', ms=21, mfc=L[par[v]] if v in par else '#FFF2B3' if v in lf else 'white', mec='black'); bx.text(v, 0, str(v), ha='center', va='center', fontsize=12)
    bx.set_xlim(-.7, N+.7); bx.set_ylim(-.8, 5.6); bx.set_aspect('equal'); bx.axis('off'); bx.set_title(title, fontsize=15)
line(b1, PLAN, 'the plan: 5 is now used twice, 9 is left over', True)
line(b2, DONE, 'after opening the green spare row', False)
H = lambda c, s='-': Line2D([], [], color=c, lw=3.5, ls=s)
Y = Line2D([], [], marker='o', ls='', ms=14, mfc='#FFF2B3', mec='black')
fig.legend([H(C[0]), H(C[1]), H(C[2]), H('#222222'), Y],
  ['parent 10: 10–7 becomes 10–1, length 9', 'parent 6: 6–1 (length 5) becomes 6–3, length 3', 'parent 5, the spare row: 5–3 is opened and becomes 5–7, length 2',
   f'{clash[0]}–{clash[1]}: the edge that took the length 5', 'numbers kept for leaves: 1, 3, 7 before and after'], loc='lower center', ncol=2, fontsize=14, frameon=False)
fig.subplots_adjust(left=.01, right=.99, top=.93, bottom=.2, wspace=.03)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/reserve.png'), dpi=90)
print('plan', ln(PLAN), 'done', ln(DONE), 'clash', clash)
