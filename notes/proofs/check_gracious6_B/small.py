"""Every tree to N edges: (1) counts of trees; (2) the centroid-rooted trees with no piece cut away from the root, one by one;
(3) the pieces of those trees when branches in every direction may be cut.  usage: small.py K CERT N"""
import sys
from cert import read
from trees import *
k, F, N = int(sys.argv[1]), Finder(read(sys.argv[2])), int(sys.argv[3])
bad = 0
OEIS = [1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301]          # A000055, trees with 1, 2, ... nodes
for n in range(1, N + 2):
    T = free_trees(n)
    assert len(T) == OEIS[n - 1]
    surv = [(c, a) for a in T for c in centroids(a) if F.find(adj_of(branch(a, None, c)), down=True) is None]
    cat = [caterpillar(a) is not None for a in T]
    for a in T:                                    # the caterpillar numbering, with the start node low
        f = caterpillar(a)
        assert f is None or (sorted(f) == list(range(n)) and is_kgracious(a, colours(a, colours(a)[f.index(0)]), f, 10 ** 6))
    none = [a for a in T if F.find(a) is None]
    print(f'{n-1} edges: {len(T)} trees, {sum(cat)} caterpillars; {len(surv)} centroid-rooted without a piece away from the root; '
          f'{len(none)} without a piece in any direction')
    for c, a in surv:
        if n > 6:
            g = F.find(a)
            print('    ', str(branch(a, None, c)).replace(',', '').replace(' ', ''), 'caterpillar' if caterpillar(a) else 'not a caterpillar;',
                  'piece: ' + str([(x[0], x[1]) for x in g[0]['cuts']]) if g else 'NO PIECE')
    bad += sum(caterpillar(a) is None for a in none)
sys.exit(bool(bad))
