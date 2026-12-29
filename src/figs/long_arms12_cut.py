# LONG_ARMS_12.md section 6: the runs of root positions reached (copied from the output of longarms12/grow.py, w = 0.3,
# three-piece end stretches).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
rows = [('height 1, cut', [(0.07, 0.13), (0.14, 0.87)]),
        ('height 1, uncut', [(0.26, 0.43), (0.56, 0.87)]),
        ('height 2, cut', [(0.14, 0.19), (0.2, 0.24), (0.25, 0.27), (0.32, 0.34), (0.35, 0.4), (0.61, 0.66), (0.67, 0.73), (0.82, 0.86)]),
        ('height 2, uncut', [(0.32, 0.37), (0.8, 0.84)])]
fig, ax = plt.subplots(figsize=(9, 2.6))
for k, (name, runs) in enumerate(rows):
    ax.broken_barh([(l, r-l) for l, r in runs], (-k-.33, .66), color='#4a7ab5' if 'uncut' not in name else '#999')
ax.set_yticks([0, -1, -2, -3]); ax.set_yticklabels([n for n, _ in rows]); ax.set_xlim(0, 1)
ax.set_xlabel('place of the root, as a share of the tree\'s length (runs of less than 2% not drawn)')
plt.tight_layout(); plt.savefig('figures/long_arms12_cut.png', dpi=160)
