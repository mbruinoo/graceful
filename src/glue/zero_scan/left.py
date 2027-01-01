"""Write DIR/skipnext.txt: the excepted pairs and every "id k" already found in the files given.
usage: left.py DIR file..."""
import sys
d = sys.argv[1]
done = {tuple(l.split()) for l in open(d + "/skip.txt")}
for f in sys.argv[2:]:
    done |= {(p[1], p[2]) for p in (l.split() for l in open(d + "/" + f)) if len(p) > 3 and p[3] == "found"}
open(d + "/skipnext.txt", "w").writelines("%s %s\n" % p for p in done)
