"""Puts the table of section 6 together from out/dem.txt and out/sweep.txt (prints markdown rows)."""
import re
g=lambda k,s:int(re.search(k+r' (\d+)',s)[1])
sw={int(l[2:4]):l for l in open('out/sweep.txt')};de={int(l[2:4]):l for l in open('out/dem.txt') if l.startswith('n=')}
for n in range(32,98):
    a=f"{g('usable cut',sw[n]):,}" if n in sw else "(all pairs)"
    if n in de: d=de[n];assert g('excluded-but-met',d)==0;print(f"| {n} | {a if n in sw else '(all '+format(g('pairs',d),',')+' pairs)'} | {g('by a cut',d):,} | {g('by search',d):,} | {g('open',d)} |")
    elif n in sw: print(f"| {n} | {a} | | | {'0' if g('usable cut',sw[n])==0 else '?'} |")
