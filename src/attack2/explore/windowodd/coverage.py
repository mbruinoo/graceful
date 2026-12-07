"""Coverage map of the odd window 4m+3 <= k <= 6m+1 (k odd) for m <= M (default 60).

Every marked cell is BUILT and checked from the definition with check.py.
  G  family G (famg.py), k = 4m+3 .. 6m-3, m >= 3
  T  family T1 (famt.py), k = 6m-1, m even
  b  topblock4 recursion (m = 1, 2; built there, re-checked here)
  .  no explicit construction (open)"""
import sys, os, json, subprocess
from check import is_top_block
from famg import G_legs
from famt import T1_legs

TB4 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'topblock4')
SNIP = """
import sys, json
sys.path.insert(0, '.')
import unified, even
out = {}
for m, k in json.loads(sys.argv[1]):
    L = unified.build(m, k) if m == 1 else even.build(m, k)
    out[f"{m},{k}"] = [list(x) for x in L]
print(json.dumps(out))
"""

def tb4(cells):
    r = subprocess.run([sys.executable, '-B', '-c', SNIP, json.dumps(cells)], cwd=TB4,
                       capture_output=True, text=True, check=True)
    return {tuple(map(int, key.split(','))): [tuple(x) for x in v] for key, v in json.loads(r.stdout).items()}

if __name__ == '__main__':
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    small = [(m, k) for m in (1, 2) if m <= M for k in range(4*m+3, 6*m+2, 2)]
    S = tb4(small)
    bad = []; cnt = {'G': 0, 'T': 0, 'b': 0, '.': 0}
    print("m   k-(4m+3) = 0, 2, 4, ...  (cells: G, T, b = built and checked; . = open)")
    for m in range(1, M+1):
        row = []
        for k in range(4*m+3, 6*m+2, 2):
            v = (k - 4*m - 3)//2
            if m <= 2: L, c = S[(m, k)], 'b'
            elif v <= m-3: L, c = G_legs(m, v), 'G'
            elif k == 6*m-1 and m % 2 == 0: L, c = T1_legs(m), 'T'
            else: L, c = None, '.'
            if L is not None:
                ok, why = is_top_block(m, k, L)
                if not ok: bad.append((m, k, why)); c = '!'
            cnt[c] = cnt.get(c, 0) + 1; row.append(c)
        print(f"{m:3d} {''.join(row)}")
    tot = sum(cnt.values())
    print(f"cells {tot}: G {cnt['G']}, T {cnt['T']}, b {cnt['b']}, open {cnt['.']}; check failures {bad}")
    print("open cells:", [(m, k) for m in range(3, M+1) for k in (6*m-1, 6*m+1) if not (k == 6*m-1 and m % 2 == 0)][:12], "...")
