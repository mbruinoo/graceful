"""Write DIR/lack.txt: rests with no fixed-offset pattern although v can carry 0 for every k."""
import sys, json
from rests import excepted, carries, line
d = sys.argv[1]
rs = json.load(open(d + "/rests.json"))
have = json.load(open(d + "/patterns.json"))
def sometimes(c):
    return c["v"] and any((e := excepted(c["par"], c["v"], k)) and not carries(*e[:2]) for k in range(30, 61))
out = [line(c) for c in rs if str(c["id"]) not in have and not sometimes(c)]
open(d + "/lack.txt", "w").writelines(out)
print("no fixed-offset pattern, never excepted:", len(out))
