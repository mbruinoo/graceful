# Referee A: long arms page twelve, §§1–3 (29 Dec 2026)

**Verdict: the three-piece lemma, the claim of §2.2 and the theorem stand. No gap found.** Target:
[`LONG_ARMS_12.md`](../../../src/lobster/LONG_ARMS_12.md). §§5–6 (observations) not read as claims; Statement D not rerun.

## Where I expected it to fail (written before the checks)

1. Three pieces: two cut edges cross the root's boundary, so one piece might have to be repaired twice.
2. The cut step: the middle piece can be off by 4 nodes, which might break "within 2K of its rough place".
3. Kind F: the replacement row (R3 for R1, R2 for R4) falling into another hole, especially near D = S/4 or D = 50 W.
4. Kind N: the two ends of the leftover interval, and R1 reaching past S − d_S.

## What happened

1. Holds. The edge p₀–p₁ has its free end in p₁, the edge p₁–p₂ in p₂: one free end per piece. After p₀'s top boundary is
   widened by w, each is repaired in its own piece. (a)–(d) hold as tabulated, root at t included; t ≤ s − 2a and t ≥ 3a
   are exactly what (d) needs. The new ends of p₀ are at opposite rims.
2. Holds. On the line the stretch's pieces keep the order p₂, p₀, p₁, so what lies below a boundary is nothing, p₂
   (off by ≤ 2), p₂ and p₀ (off by the error of p₁, ≤ 4), or all (0). Each is at most 2 per block below. The page states
   the bound without this reason; one sentence would help.
3. Holds. The distances quoted are right and also clear the hole widths at D = 50 W and D = S/4. All five intervals cover
   [c_N, |N| − d_N], and x stays in [α, size − β] in each.
4. Holds. R1's top t = S + w − 6.5W is at most S − d_S since w ≤ W. Leftover ends: ≥ −6.5 W and ≤ 7 W from |N|/2.

Also checked by hand: m < 1.39 W (condition 2); c, d ≤ 5W − 1.2 w_X (every case); α, β ≤ 6.4 W; Fr holes of kind N
within 8.5 W; K ≤ 5·2^H − 2 and 8K + 2E + 20 < 2^H(20e + 60) ≤ μ; the end places of reader B's §3 for p₀ (depth 0 and
place 1), p₁ (place 1 and a free end) and p₂ (free end and unused end); the example under the theorem. Nothing else taken
from reader B's §§2–3 and 7 depends on the number of pieces.

## Own program

`python3 work_long_arms_12_A/check.py 300` ([`check.py`](work_long_arms_12_A/check.py), output
[`out.txt`](work_long_arms_12_A/out.txt)); no code of the authors used or run. At every junction it builds the row the
proof names, then re-checks the rough labelling from scratch (a matching of boundaries to cut edges, halfway; (a)–(d);
margins m(N); pieces ≥ μ), in exact arithmetic with W = 200,000.

* Lemma and end-stretch places: 21,000, no failure.
* Heights 1 to 5, 300 trees each, about 82,600 root places, with sizes, D and t pushed to the interval ends and hole
  edges: **0 failures**.
* Controls, all fail as they must: no three-piece places (96 of 100 trees); kind N over kind N (100 of 100); kind F without
  the replacement rows (34 of 100); three pieces below t = 3a (38 of 100).

**Limits.** Rough labellings only: lengths are idealised. No real tree was labelled and §3 (rounding, end places) was
checked by hand only. Trees of height at most 5.
