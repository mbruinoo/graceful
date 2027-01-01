import sys
from trees import rooted, parents
for n in range(1, int(sys.argv[1]) + 1):
    for t in rooted(n):
        print(n, *parents(t))
