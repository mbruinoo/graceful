# maxcl.py FILE K: rooted trees in FILE with at least K leaf classes
import sys
from cover import parse
from corol import names
for t in open(sys.argv[1]):
    A=parse(t.strip());nm=names(A)
    if len({nm[x] for x in range(1,len(A)) if len(A[x])==1})>=int(sys.argv[2]):print(t.strip())
