"""Summarise ./lf output: largest d at each j, share of nodes with d = 0 that have no growth completion, and for dead
ends how many brackets before death d had become positive.   python3 lfsum.py lf10.txt"""
import sys, re
from collections import Counter
for fn in sys.argv[1:]:
    txt = open(fn).read(); m = int(re.search(r'm=(\d+)', txt).group(1))
    rows = re.findall(r'^ (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|(.*)$', txt, re.M)
    maxd = {int(j): max(int(x.split(':')[0]) for x in h.split()) for j, *_, h in rows}
    trap0 = {int(j): (int(b), int(a) + int(b)) for j, n, a, b, c, h in rows}
    dead = re.search(r'dead ends.*?: (\d+);.*?:(.*)', txt)
    pairs = [tuple(map(int, re.match(r'\((-?\d+),(-?\d+)\):(\d+)', t).groups())) for t in dead.group(2).split()]
    tot = sum(c for _, _, c in pairs); never = sum(c for jd, jp, c in pairs if jp < 0)
    gap = Counter()
    for jd, jp, c in pairs:
        if jp >= 0: gap[jp - jd] += c
    early = sum(c for g, c in gap.items() if g >= (m - 1) // 2)
    med = None; acc = 0
    for g in sorted(gap):
        acc += gap[g]
        if acc * 2 >= tot - never: med = g; break
    print(f"m={m}: largest d by j (j: d) " + ' '.join(f"{j}:{maxd[j]}" for j in sorted(maxd, reverse=True)))
    print(f"   d=0 nodes with no growth completion, by j: " + ' '.join(f"{j}:{trap0[j][0]}/{trap0[j][1]}" for j in sorted(trap0, reverse=True) if trap0[j][1]))
    print(f"   dead ends {tot}: d stayed 0 to the end {never} ({100*never/tot:.1f}%); otherwise d turned positive a median of {med} "
          f"brackets before death, at least {(m-1)//2} brackets before in {100*early/tot:.0f}%")
