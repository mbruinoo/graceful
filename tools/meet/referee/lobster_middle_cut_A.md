# Referee A on the cut statement for middle pairs (26 Dec 2026)

**Verdict: stands with repairs.** The cut, the choice of d and the corollary for q ≥ p + 2 have no gap: each piece is asked exactly for a pair of Statement T. My own builder, written before I opened the writer's code, made 89,062 of the promised labellings on words of 50 to about 125 nodes; all pass a test from the definition. For q = p + 1 my second program also closes every branch. The repairs are to wording, and one matters: **for q = p + 1 the text gives neither a range for p and q nor the parity condition that its layout needs.**

Under review: [`MIDDLE.md`](../../../src/lobster/middle/MIDDLE.md) §1 (F1 to F3) and §2 only. Programs: [`work_middle_cut_A/`](work_middle_cut_A/); they share no code with the writer's.

| Part | Verdict |
|---|---|
| Cut statement | **NO GAP FOUND** |
| Corollary, q ≥ p + 2 | **NO GAP FOUND**; the numbers 24 and 26 can be 16 and 17 (§4) |
| q = p + 1, some beginning x has a(x) = p + 1 | **NO GAP FOUND** (d = 5) |
| q = p + 1, the count jumps | second program: 0 open; hypotheses missing in the text (repairs 1, 2) |
| F1, F2, F3 | hold as used |

## 1. Lines to repair

1. **"q = p + 1": no range.** In the layout the long pieces are smaller than x and y, because the core takes nodes from both ends of the word. With my layouts (core of at most 12 nodes), **p ≥ 36 and q ≤ A − 36** is enough: the core has at most 11 nodes on side 0, so each long piece keeps at least 26 there, and by F3 at least 38 nodes in all. Between 24 and 36 the jump case is not shown. (The cut case is fine from 24 on.)
2. **"q = p + 1": parity.** The corollary asks only that no *first or last part* is parity-type. The two long pieces here lie *inside* the word, so this does not cover them. Say: "no part of the word with at least 25 nodes is parity-type". Without a regular stretch of 6 letters this follows from F4 for pieces of 30 nodes, which the range in 1 gives. `zones.cpp` leaves parity out, so the text has to say it.
3. **"the same count at eight choices of the two large sizes"** is not a reason for all sizes. The reason: every pair asked from a long piece has both entries at most 5, so its size never enters. That is how my program is built (§3); the writer should say whether it is so in mode S too.
4. **Parity-type, definition.** "only 2 0 2 0 …" must include 0 2 0 2 …, as in reader B's Lemma 1.
5. **"(p > q is the same with the word read backwards.)"** Give the range: p ≥ q + 2, q ≥ 24, p ≤ A − 26.
6. **F1.** Say that both entries are places that exist. In the Cut statement this is true: p and q exist in w, so δ < a(x) and ε < t(y).

## 2. The hypotheses of T, piece by piece

T as in README §43.1: at least 19 nodes; the smaller entry at most 4; if it is 0, the larger at least 5; different if on one side; both counted from the bottom, or both from the top; not excluded.

* **x is counted from the top:** (δ, d), where δ is the depth of p in x. **y is counted from the bottom:** (d, ε). The two are never mixed within one piece.
* **δ, ε ≥ 1.** d is one of 1 … 4, so the smaller entry is 1 to 4. At most two values are forbidden, so one is left. d exists: every side has at least 6 nodes.
* **One of them 0, both at most 4.** d = 5 is on a side with a spine end, which has at least 7 nodes. It differs from δ and ε.
* **The case left out is really outside this cut.** If δ = 0 then d ≥ 5; if ε ≥ 5 then d ≤ 4.
* **The joining edge.** Its sum is |x| − 1 − d + d, the only one missing. This is Kotzig's Lemma 5.
* **Parity.** From 25 nodes on, an excluded pair forces a parity-type word (Lemma 1), so "not parity-type" is enough. It cannot be dropped: with regular pieces, in 1,182 of 2,088 cases no d from 0 to 5 is allowed, for example 1¹³ | 1¹³ with δ = ε = 0.
* **Corollary.** a(x) grows by at most 2 per letter, so it takes one of two neighbouring values. Both cases give δ and ε as claimed.

## 3. What I ran

| What | Program | Result |
|---|---|---|
| Cut statement: random and nearly regular words, 50 to about 125 nodes | `cutA` mode 0 | 63,238 labellings, all built, 0 wrong. In 15,465 a piece has exactly 25 nodes; in 7,827 a piece is one letter away from parity-type |
| Corollary, q ≥ p + 2 | `cutA` mode 1 | 10,662 labellings, 0 wrong |
| Corollary with 16 and 17 | `cutA` mode 2 | 15,162 labellings, 0 wrong |
| q = p + 1 at a jump | `jumpA 12 13` | **3,463 branches closed, 0 open**; at most 13 letters read |
| the same on whole words of about 130 to 160 nodes | `jumpA` | 1,500 labellings, 0 wrong |
| F2, F3 | `factsA` | all words to 22 nodes: smallest sides 7 and 6; F3 holds in 547,492 cases |
| Lemma 1 | `factsA` | sample of about 21,000 words at each size 20 to 27: every excluded pair of T is in a parity-type word |
| Small sizes, complete search | `smallA 14` | below |

**The jump, second program.** The word is u M₁ M₂ v. M₁ lies lowest, u and v share one layer, M₂ lies highest. M₁ and M₂ are only asked for pairs of T with entries at most 5. The program reads letters at the two ends of the word and around the jump, and nothing else. With fewer letters read or a smaller core, branches stay open (12 at 10 letters).

**No impossible promised pair can be small.** The Cut statement starts at 50 nodes, the corollary at A ≥ 52, so a complete search cannot reach either. What it shows is how the bounds would fail lower down: at 14 nodes, 2 2 2 1 2 with (2, 4) is impossible and not excluded. At that size all 23 pairs with q = p + 2 and three free places outside on each side are met.

## 4. My own lead: the corollary holds from 16 on

> If q ≥ p + 2, **p ≥ 16 and q ≤ A − 17**, then (p, q) is met, with the same proviso on parity.

*Reason.* The proof uses the bounds only for "at least 25 nodes". Now x and y have at least 17 nodes on side 0. By F3, a ≤ 2b + 1, so they have at least 8 on side 1: 25 together. ∎ One writer (me), not refereed.

## 5. Not checked

* §3 to §7 of `MIDDLE.md`, and Statement T itself (taken as **Proved**).
* I read `zones.cpp` after my own program was done, but did not run it; the count 5,280 is not reproduced. My layouts are fewer than the writer's, so the counts need not agree.
* q = p + 1 at a jump with p < 36 or q > A − 36.
* F2 and Lemma 1 above the sizes in the table rest on reader B's proof.

## 6. How to run

```sh
cd tools/meet/referee/work_middle_cut_A
for f in cutA jumpA smallA factsA; do g++ -O2 -std=c++17 -o /tmp/$f $f.cpp; done
/tmp/cutA 11 6000 0 ; /tmp/cutA 12 6000 0 ; /tmp/cutA 41 800 0      # about 4 minutes for each long one
for s in 21 22 23; do /tmp/cutA $s 5000 1; done
/tmp/cutA 31 5000 2 ; /tmp/cutA 32 3000 2
/tmp/jumpA 12 13 ; /tmp/smallA 14 ; /tmp/factsA
```
