# Referee of "one strip per hub" (lead in distinct_C.md, against distinct_B_31dec.md), 31 Dec 2026

## Verdict: stands, with one small repair (in Theorem 2) and some wording

* **Theorem 1: at least n − C·n^(8/9)·ln n different lengths. No gap found.**
* **Theorem 2 with c = 1/91 (and every c < 1/90): holds after the repair below.** As written, with "k_s tops to serve" kept from the page, one step is false.

## The gap (Theorem 2)

The lead says the surplus θk_s/m covers the shift (at most 7|H|) once m|H|/k* < n^(−c). That needs **k_s ≥ k\***. On the page k_s counts the tops *to serve* in round H, and §5 makes every node with a tail special, so it is not served there.
A high hub has at least k* pieces, but nearly all of them may have tails: k_s can be anything from 0 up.

* **Tree.** One hub with n/2 leaves. R ≈ n/(k*·h) further high hubs (R = n^(39.38c)), each with k* one-node pieces that have a hub with h+1 leaves below, and about m·R more leaves (n^(44.44c), less than k* = n^(48.6c)).
* Here q_H is about 1/2 or more, at least half of these hubs have ℓ(s) ≥ R/2, and their tops to serve are only the leaves. Each such hub is short of about q_H·ℓ(s) places in every block, far above the surplus θk_s/m.
* About m·R² = n^(83.82c) tops are left over. The claim was none, and (4) allows at most n^(1−10.06c) = n^(80.94c). The shortfall bound m|H|² does not rescue it either (m|H|²/n = n^(−1.14c)).

**Repair (one sentence).** In Theorem 2 give hub s the strip ⌊B·k_s/n_H⌋, where **k_s counts all its pieces, with or without tails**, and n_H = Σk_s (the page's q_H = (1+θ)n_H/M already uses this n_H).
Then k_s ≥ k*; at most k_s tops are to be served; the strips still fit in a block; places have mean at least (1+θ)k_s/m − 14|H|; θk_s/m ≥ θk*/m = n^(42.54c) beats |H| ≤ 2n^(42.4c); and θk_s/m beats √(k_s L/m) + L because m/k* < n^(−2c).
So whp round H leaves nobody over. The strips of tailed tops are wasted, which costs nothing. No exponent changes.
(Theorem 1 has no tails: there k_s counts the kept pieces, and its bound does not need k_s ≥ k*.)

## What else was attacked

| point | outcome |
|---|---|
| Equal strip size used anywhere | π one-to-one: it is a shift inside disjoint intervals. (★): y/2 lies in the span of one strip, spans are disjoint. (F1)–(F4), the round lemma, the low-hub zone and the reserve supply use only these two facts and Z_H. None uses g |
| Block ends and short strips, π undefined | Treated by the page's own coin: the class probabilities stay q_j, ρ, ρ. A strip shorter than ℓ(s) gives no places; the lower bound still holds |
| Theorem 1: shift once per hub and block | q_H(1+ℓ(s)) with q_H = k/M and ℓ(s) < \|H\|; over m\|H\| pairs at most C·m\|H\|². The square-root terms are √(m\|H\|nL) + m\|H\|L. Correct for any sizes k_s |
| Theorem 1: what g was also used for | M becomes the largest multiple of m; "pieces aside" costs (\|S\|+m+h)/n + ρ; the table row \|H\|/g and the condition H ≤ g go. In Theorem 2, M is the least multiple of m |
| Theorem 1 exponents, exact fractions | Largest is −1/9. It is reached by hub up edges, aside, parents in E, 1/w, matching j = 0 (carries ln n), fourth root, m\|H\|²/n |
| Theorem 2 exponents, c = 1/91, exact fractions | All strict; least slack 0.02c. Matching j = 0: −10.107c < −10.06c; shift: −1.14c < −c; hw/m: −1.02c < −c |
| Supremum | With h > 3, thin > h+3, w > 1, m > h+w+1: round 0 gives k < N−42 and the shift 2k > N+6 (k, N = 1/c, in units of c), so N > 90 |

**Scope.** Sizes and logic read by hand; [`exps.py`](work_strip/exps.py) ([output](work_strip/exps.out)) redoes the arithmetic. Referee C's construction program builds Theorem 1 only, so it could not have met the gap; it was not rerun.
