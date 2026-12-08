import sys, collections, replay, pl, re
cnt = collections.Counter()
for f in sys.argv[1:]:
    for line in open(f):
        r = replay.run(line)
        if not r: continue
        for lo, mv in r:
            if mv is None or mv[0] != 'D': continue
            k, g1, g2, ee = mv
            w = pl.word(lo, g1, g2)
            m0 = re.match(r'^(0*)(.*?)(2*)$', w)
            mid = m0.group(2)
            # compress middle into tiles
            tiles = re.findall(r'1|20', mid)
            cnt[(g2 - g1, ''.join('a' if t == '1' else 'B' for t in tiles))] += 1
for k, v in sorted(cnt.items(), key=lambda x: -x[1])[:40]: print(v, k)
