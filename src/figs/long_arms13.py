# LONG_ARMS_13.md: the new order (S put into B's line) and which places the orders reach (schematic lengths).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig, ax = plt.subplots(2, 1, figsize=(10, 4.4), gridspec_kw={'height_ratios': [1.3, 1]})
a = ax[0]; a.axis('off'); a.set_xlim(0, 100); a.set_ylim(-9, 9)
def bar(y, parts):
    x = 0
    for name, ln, col in parts:
        a.add_patch(Rectangle((x, y-1.3), ln, 2.6, color=col)); a.text(x+ln/2, y, name, ha='center', va='center', fontsize=9); x += ln
B = [('X (long, set free)', 44, '#cfd8dc'), ("Y's root part", 12, '#8fb8de'), ('R_B', 4, '#555'), ("rest of Y", 26, '#8fb8de')]
a.text(0, 6.8, "B's line: B's parent stretch R_B with the rest of Y just above it", fontsize=10)
bar(4, B)
a.text(0, -1.3, 'the new order: the small stretch S, with the junction u and its parent stretch R inside it, goes into the gap above R_B', fontsize=10)
bar(-4.5, B[:3] + [('S', 4, '#f4c27a'), ('R', 3, '#c62828'), ('S', 6, '#f4c27a')] + B[3:])
a.annotate("root z", (67, -5.8), (76, -8.6), arrowprops=dict(arrowstyle='->'), fontsize=9)
b = ax[1]; S, Bl = 6, 76; N = Bl + S
for y, name, runs in ((1, 'the four orders (page eight)', [(1, S), (S, 2*S), (Bl-S, Bl), (Bl, N-1)]),
                      (0, 'with the new order', [(1, Bl-S-.6), (Bl-S+.6, Bl-.9), (Bl+.9, N-1)])):
    b.broken_barh([(l/N, (r-l)/N) for l, r in runs], (y-.32, .64), color='#4a7ab5')
b.set_yticks([0, 1]); b.set_yticklabels(['with the new order', 'four orders alone'], fontsize=9); b.set_xlim(0, 1)
b.set_xlabel("root places reached, as a share of the junction's length (|B|/S = 13 drawn; the two gaps are drawn wider than they are)", fontsize=8)
plt.tight_layout(); plt.savefig('figures/long_arms13.png', dpi=160)
