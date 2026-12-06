# tables.py: print a family json as the markdown tables used in REPORT.md.
import sys, json
F = json.load(open(sys.argv[1]))
for part, name in (("e", "Even part (aligned, image y = 2v+1, shift 2(v-u))"), ("o", "Odd part (anti, image y = 2v, shift 2(v-u)-1)")):
    rows = sorted(b for b in F["blocks"] if b[0] == part)
    print(f"{name}, {len(rows)} blocks:\n\n| s | v | n | a_s | a_v | a_n |\n|---|---|---|---|---|---|")
    for p, s, v, n, a, b, c in rows: print(f"| {s} | {v} | {n} | {a} | {b} | {c} |")
    print()
