"""Puts the table of section 6 together from out/dem.txt and out/sweep.txt (prints markdown rows)."""
import re
g=lambda k,s:int(re.search(k+r' (\d+)',s)[1])
sw={int(l[2:4]):l for l in open('out/sweep.txt')};de={int(l[2:4]):l for l in open('out/dem.txt') if l.startswith('n=')}
for n in range(32,65):
    a=f"{g('usable cut',sw[n]):,}" if n in sw else "(all pairs)"
    if n in de: d=de[n];assert g('excluded-but-met',d)==0;print(f"| {n} | {a if n in sw else '(all '+format(g('pairs',d),',')+' pairs)'} | {g('by a cut',d):,} | {g('by search',d):,} | {g('open',d)} |")
    else: print(f"| {n} | MISSING |")
assert all(g('usable cut',sw[n])==0 for n in range(65,85)); print("| 65 to 84, each | 0 | | | 0 |")
pt=[l for l in open('out/sweep_part.txt')]; assert {int(l[2:4]) for l in pt}>=set(range(65,98)) and all(g('usable cut',l)==0 for l in pt)
print("| 85 to 97, each | 0 (short mode) | | | 0 |")
