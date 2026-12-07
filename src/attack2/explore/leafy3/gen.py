# Write all leafy trees on n vertices as "<canon> a-b a-b ..." lines (input for cvsearch).
import sys
from lib3 import leafy_trees, canon
n = int(sys.argv[1])
for E, SE, w in sorted(leafy_trees(n), key=lambda t: canon(t[0])):
    print(canon(E), ' '.join(f'{a}-{b}' for a, b in E))
