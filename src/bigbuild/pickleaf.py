"""pickleaf.py SEED < "a-b a-b ...": print one leaf of the tree, drawn with random.Random(SEED) (rulebench.sh)."""
import sys, random, collections
E = [tuple(map(int, e.split("-"))) for e in sys.stdin.read().split()]
deg = collections.Counter(v for e in E for v in e)
print(random.Random(int(sys.argv[1])).choice(sorted(v for v in deg if deg[v] == 1)))
