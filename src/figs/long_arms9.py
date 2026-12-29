# figures/long_arms9_relax.png : LONG_ARMS_9.md. Numbers printed by src/lobster/longarms9/relax.py (step 8) and tall.py.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4.5))
H = [1, 2, 3, 4, 5, 6, 7]
for lab, vals, col in [('lowest parent stretch 0.03 of an end stretch', [97, 98, 98, 99], '#1f6fd0'),
                       ('0.1', [90, 89, 92, 94, 96.5, 98.5, 100], '#3a9d4a'),
                       ('0.3', [51, 48, 47, 42, 71, 75.5, 76], '#e8801a'),
                       ('1 (equal)', [3, 0, 0, 0], '#c0392b')]:
    ax.plot(H[:len(vals)], vals, 'o-', color=col, label=lab)
ax.axvline(4.5, color='gray', lw=.8, ls=':'); ax.text(4.6, 12, 'from 5 on: random, not complete,\nskeletons (10 each)', fontsize=8, color='gray')
ax.set_xlabel('height of the skeleton'); ax.set_ylabel('% of asked root positions that build'); ax.set_ylim(-3, 105)
ax.set_title('the same rule with longer parent stretches (each one 8 x the one above)', fontsize=11); ax.legend(fontsize=8, loc='center right')
plt.tight_layout(); plt.savefig('figures/long_arms9_relax.png', dpi=150)
