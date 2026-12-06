# Coverage table: Theorem 21.5 vs new rules (F, G) vs exact deal reach vs sum condition.
from cov import bases_for, thm215
from reach import reach, multisets
from sumcond import sum_ok
from rules import theorem_F, theorem_G
import sys
for J, H in [(3,8),(4,7),(5,6),(6,5),(7,5),(8,4),(9,4),(10,6),(11,4),(12,3),(13,3),(14,4),(15,3)]:
    B = bases_for(J); n = t = fg = r = s = 0
    for sz in multisets(J, 1, H):
        n += 1; t += thm215(J, sz)
        fg += bool(theorem_F(list(sz)) or theorem_G(list(sz)))
        r += any(reach(S, b0, sz) for _, S, b0 in B)
        s += any(sum_ok(S, b0, sz) for _, S, b0 in B)
    print(f"| {J} | 1..{H} | {n} | {t} | {fg} | {r} | {s} |", flush=True)
