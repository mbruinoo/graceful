from mine_lib import *

def main():
    path = sys.argv[1]; smin = int(sys.argv[2]) if len(sys.argv) > 2 else 2; smax = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    tot = defaultdict(lambda: [0, 0]); cnt = defaultdict(lambda: [0, 0, 0, 0])  # (s,f) -> live&f, dead&f, live&!f, dead&!f
    for tag, n, adj, rows in parse(path):
        ti = TreeInfo(adj)
        for line, live in rows:
            s = len(line)
            if s < smin or s > smax: continue
            tot[s][live] += 1
            for f, v in features(line, ti).items():
                if v is None: continue
                c = cnt[(s, f)]; c[(0 if live else 1) + (0 if v else 2)] += 1
    print("s  live  dead  P(live)")
    for s in sorted(tot): l, d = tot[s][1], tot[s][0]; print(s, l, d, "%.3f" % (l / (l + d)))
    fs = sorted({f for (_, f) in cnt})
    print("\nfeature: per s  P(live|f) P(live|not f)  [live without f, dead with f]")
    for f in fs:
        out = []
        for s in sorted(tot):
            a, b, c, d = cnt[(s, f)]
            p1 = a / (a + b) if a + b else float('nan'); p0 = c / (c + d) if c + d else float('nan')
            out.append("s%d %.2f/%.2f [%d,%d]" % (s, p1, p0, c, b))
        print("%-20s" % f, "  ".join(out))
main()
