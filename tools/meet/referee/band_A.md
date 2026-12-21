# Referee report band_A: bandfix, dmine, alphabet, families1 (21 Dec 2026)

**Result.** No item is false. Every all-sizes argument in the four write-ups holds. One wording error in
[`src/dmine/WRITEUP.md`](../../../src/dmine/WRITEUP.md) §2 and §5 is repaired below: when the long leaf is kept, the
bands are *up* bands, not "shifted down". Two minor scope remarks are recorded as well. My own brute-force code (in
[`work_bandA/`](work_bandA/)) shares no code with the authors' programs and found 0 disagreements in every range
checked.

| # | item | where | verdict |
|---|---|---|---|
| 1 | Sorted-matching lemma | bandfix §1 | NO GAP FOUND |
| 2 | B1 down repair | bandfix §2 | NO GAP FOUND |
| 3 | B2 up repair | bandfix §2 | NO GAP FOUND |
| 4 | B3 offset rule | bandfix §1–2 | NO GAP FOUND (it is the lemma restated) |
| 5 | B4 down creation | bandfix §2 | NO GAP FOUND |
| 6 | B5 up creation | bandfix §2 | NO GAP FOUND |
| 7 | A band touching the top (M = n−1) cannot be repaired in one step, so "top-band" walks build only what graceful inserts build | bandfix §2 | NO GAP FOUND |
| 8 | Run-count formula for the two intermediates of a D move (δ_A, δ_B) | dmine §2 | GAP (wording), REPAIRED: the counts are right; the keep-long side has up bands |
| 9 | Essential ⇔ δ_A ≥ 1 and δ_B ≥ 1 ⇔ the T5b condition | dmine §2 | NO GAP FOUND |
| 10 | Row k of the colour tree is the same for all m ≥ 2k−1 | alphabet §2 | NO GAP FOUND |
| 11 | The first red is in row 4 for every m ≥ 6 | alphabet §2 | NO GAP FOUND (m = 6 rested on data; a one-line hand argument is supplied) |
| 12 | The partition is a sufficient state | alphabet §1 | NO GAP FOUND |
| 13 | R3 (L ≡ 7, 13 mod 15, and L = 1; all a, b) | families1 §3 | NO GAP FOUND |
| 14 | R4 (L ≡ 1 mod 15, L ≥ 16; a or b even) | families1 §3 | NO GAP FOUND |
| 15 | F1 (L ≡ 1 mod 3, L ≥ 4; a or b ≥ d with the parity of d) | families1 §2–3 | NO GAP FOUND (one unused edge case in the §2 gap count is noted) |

**Argued for all sizes** (as checked by me): items 1–15 above, once the dmine wording is repaired.
**Only checked by computer, and not refereed here:** the walk and normal-form Observations (bandfix §3, n ≤ 16), the
greedy tables (bandfix §4), the dmine tournament, buildability and class tables (§3–4), the alphabet counts, the
minimality of the partition state and the staircase-prefix tournament (§1, §3–4), and the families1 coverage and
negative results (§1, §4–5). Where I re-ran one of these, I say so below.

---

## 1–7. `src/bandfix/WRITEUP.md`

**Claims.** The setting is a line on n dots whose brackets have lengths 1..n−1, except that D is doubled and M is
missing. A leaf goes in at gap g on dot v. Brackets over g (one end below g, the other at or above it) grow by 1, and
the new bracket has length e = |v′ − g|.

* *Lemma.* Sort the old brackets by length, with ties broken so the unshadowed bracket comes first. Then ℓ_i + c_i is
  nondecreasing. So the new multiset minus e equals the sorted target t iff c_i = t_i − ℓ_i ∈ {0,1} for every rank i.
* *B1* (D < M). The new line is graceful iff e ≥ M+1 and the shadow is one D-bracket ∪ {lengths D+1..M−1} ∪
  {lengths ≥ e}.
* *B2* (D > M). The new line is graceful iff e ≤ M and the shadow is {lengths ≥ e} minus {M+1..D−1 and one D}.
* *B4.* Start from a graceful line. The result is a down band (D, M) iff the shadow is {≥ e} minus {D..M−1}, with
  e ≤ D < M ≤ n.
* *B5.* The result is an up band (D, M) iff the shadow is {≥ e} ∪ {M..D−1}, with M < D ≤ e.
* *B3.* With r the rank of the new bracket, a row below r has new offset o + c, and a row at or above r has new offset
  o + c − 1.
* *Corollary.* If M = n−1, B1 needs e = n. Then the gap is an end gap and the shadow is empty, but the band is not
  empty.

**Reading of the arguments.** The lemma is right: if ℓ_a < ℓ_b then ℓ_a + c_a ≤ ℓ_b. At a tie the order is set by c.
A nondecreasing sequence equals the sorted multiset. I redid B1, B2, B4 and B5 rank by rank and get the authors'
conditions:

* *B1.* On a band rank i ∈ [D+1, M] we have ℓ_i = i−1, so t_i ≥ i forces t_i = i, c_i = 1 and i < e. Off the band,
  c_i = [i ≥ e].
* *B2.* On a band rank i ∈ [M, D−1] we have ℓ_i = i+1, which forces t_i = i+1, i ≥ e and c_i = 0.
* *B4.* Removing e at rank r is legal only when r ≤ D+1. Then c = 1 on [e, D−1], 0 on [D, M−1] and 1 on [M, n−1].
* *B5.* Removing e at rank r is legal only when r ≥ D−1, so e ≥ D. The case e = D gives the same shadow {≥ M} from
  either tie rank.

In every case the tie order matches the forced c values, which agree on the two D-brackets. Gracefulness follows
because a tree with lengths 1..n on n+1 dots is graceful. B3 is arithmetic on top of the lemma: a row's new rank is i
below r and i+1 at or above r. The corollary uses e ≤ n, which holds because the longest bracket possible on n+1 dots
has length n. A walk whose band always touches the top can therefore never become graceful again once it has a band.
So its graceful end lines are exactly those built by single graceful inserts. I also checked the two-step "near-miss"
description of §3 by hand: B4 with e = D and hole {D}, then B1 with M = D+1 and e = D+2. I also checked the worked
example: edges 0-4 0-2 2-3 1-4 give lengths 1..4.

**Independent check.** [`work_bandA/band.cpp`](work_bandA/band.cpp) uses its own enumerator of all lines with a given
length multiset. It runs every gap and every parent, for every graceful line and every one-band line on n = 3..10
dots: 179,134,548 inserts, 1,440,564 one-band lines at n = 10. The checks were:

* B1 and B2 as iff-predicates against actual gracefulness;
* B4 and B5 as a full prediction of the class of the result (graceful, down (D, M), up (D, M) or other) from the
  shadow and e;
* the lemma at every gap;
* B3 on every down-to-down insert;
* the corollary: 70,923,456 inserts on top-band lines at n = 10, none graceful.

0 disagreements in every check. Run time is 12 s for n ≤ 10.

## 8–9. `src/dmine/WRITEUP.md` §2

**Claim 8.** Take a graceful after-line on n dots and a T4-valid leaf pair (x1, d1) and (x2, d2) with d1 < d2. Write
the middle rows as letters: s for a "1" over x1, l for a "1" over x2, B for a "02". Then:

* Removing x2 leaves lengths 1..n−2 with δ_A values missing and δ_A doubled, where δ_A is the number of runs of 1s in
  J · (s→0, l→1, B→01).
* Removing x1 does the same with δ_B, the number of runs of 0s in (s→1, l→0, B→01) · I.
* Each defect is "a band of consecutive rows shifted down by one".

**Verdict: GAP (wording), REPAIRED.** The count is right and the argument is right for the keep-short side. A
maximal run of drops p..q puts value p−1 twice and leaves q empty. That is a down band (doubled p−1 below missing q).
When p = d1 the collision is with row d1−1, which exists because J = 1 forces d1 ≥ 2.

The "mirror argument" for the keep-long side gives the opposite orientation. There a maximal run of rows p..q that
*stay* (0s), between rows that drop, leaves p−1 empty and doubles q. That is an **up band** (missing below doubled):
rows p..q are one row too long. When I = 0 and the run reaches d2, the collision is with row d2+1 dropping onto d2.
(d2 = n−1 forces I = 1.)

So the sentences "bands of consecutive rows shifted down by one" (opening paragraph, §2 and §5 item 1) are false for
the keep-long intermediate. Repair: "removing the long leaf leaves δ_A down bands; removing the short leaf leaves δ_B
up bands". This orientation is what `src/bandfix` uses (B1 and B2 are both needed). The (1,1) moves of §3 therefore
have one down-band and one up-band intermediate.

**Claim 9.** A D move is essential iff δ_A ≥ 1 and δ_B ≥ 1, iff t ≥ 1 or (t, I, J) = (0, 0, 1), with t = #l + #B.
**Verdict: NO GAP FOUND.**

* δ_A = 0 ⇔ J = 0, no l and no B ⇔ (t = 0 and J = 0).
* δ_B = 0 ⇔ no l, no B and I = 1 ⇔ (t = 0 and I = 1).
* So "both positive" ⇔ t ≥ 1 or (t = 0, J = 1, I = 0), which is the disjunction in T5b.

An intermediate is graceful iff δ = 0.

**Independent check.** [`work_bandA/dmine_ref.py`](work_bandA/dmine_ref.py) and
[`lines.py`](work_bandA/lines.py) take every leaf pair of every graceful line on n = 4..10. A pair counts as a D move
when removing both leaves leaves a graceful line: 56,854 moves at n = 10, all n ≤ 10 included. For each move the
script parses the T4 word, computes both strings, removes each leaf alone and compares. The results:

* missing and doubled counts: 0 disagreements;
* essential against the T5b condition: 0 disagreements;
* orientation: every keep-short intermediate with a defect was all down bands (27,528 at n = 10), and every
  keep-long one was all up bands (26,564 at n = 10).

## 10–12. `src/dectree/alphabet/WRITEUP.md`

**Claim 10.** For m ≥ 2k−1, the colour string of row k (nodes in the lexicographic order of starts (a_1..a_k),
a_j ≤ j−1) does not depend on m. **NO GAP FOUND.**

* Bracket j is the cell (a, b) with a + b = j−1, because its right foot is m−1−(j−1−a). Left feet lie in [0, k−1]
  and right feet in [m−k, m−1]. These sets are disjoint for m ≥ 2k.
* At m = 2k−1 only slot k−1 is shared. Row-vertex k−1 is touched only by the cell (k−1, 0), and column-vertex k−1
  only by the cell (0, k−1). Both are bracket k, so at most one of them carries an edge, and identifying them
  changes no cycle.
* Colours depend only on forest status after rows 1..k−1 and 1..k, both of which are m-free.

(Nit: k = 1 needs m ≥ 2.)

**Claim 11.** The first red is in row 4 for every m ≥ 6. **NO GAP FOUND.**

* A cycle of distinct brackets uses distinct antidiagonals. A 4-cycle needs four of them in [0, k−1], so k ≥ 4, and
  longer cycles need k ≥ 6. This covers rows ≤ 3 for m ≥ 5 and gives a red in row 4 for m ≥ 7: cells (0,0), (0,2),
  (1,0), (1,2), with exactly 2 reds.
* The write-up takes m = 6 from data. A hand reason: rows 1–3 are stable at m = 6, and 0-5, 0-4, 0-3 then 3-5
  closes the triangle 5 = 3 + 2 in row 4.

**Claim 12.** The coloured subtree below a green node depends only on the slot partition (given m and the row).
**NO GAP FOUND.** Each later colour is "do the two feet already share a component", and the next partition is the
merge. Both are functions of the partition.

**Independent check.** [`work_bandA/alpha_ref.py`](work_bandA/alpha_ref.py) checks the stable rows for k ≤ 8 and
m ≤ 16. Rows are identical for all m ≥ 2k−1 and differ at m = 2k−2 for k = 3..8. Stable greens and reds are 1, 2, 6,
22, 100, 536, 3352, 23828 and 0, 0, 0, 2, 10, 64, 400, 2988, as in the write-up. The first red is in row 4 for
m = 6..16 and in row m−1 for m = 4, 5.

[`work_bandA/state_ref.py`](work_bandA/state_ref.py) computes the full subtree signature of every node for m ≤ 12. No
(row, partition) group has two signatures (sufficiency). As a check of the Observation, no two partitions in a row
share a signature (minimality, m ≤ 12). The per-row state counts match the table in §1 (for example m = 12, rows
4–10: 16, 58, 246, 737, 1736, 2120, 511).

## 13–15. `src/families1/WRITEUP.md`

**Claims.** The core C1(M) is the line B A q_1 q_3 … q_4 q_2 w, with T = M+2. Its brackets are B–w = T, A–w = T−1
and e_i = T−2−i. Gaps work as follows:

* A left gap g is crossed by exactly the 2g−2 longest brackets.
* A right gap T−j is crossed by the 2j+3 longest.
* Two blocks of t leaves at crossing counts k1 < k2 give a graceful line iff the blocks supply
  [T−k2+1, T−k2+t] and [T−k1+t+1, T−k1+2t].

The families are R3 (y/x or x/y blocks at s = (L+8)/5, resp. (L+7)/5), R4 (two x-blocks at s = (L+9)/5) and F1 (the
word x^u p_L x^(u+d) at gap h+2 of C1(L−1)).

**Verdict for each: NO GAP FOUND.** I re-derived every line:

* the core lengths, and that the slots of q_1..q_M fill 2..T−1 (⌈M/2⌉ + ⌊M/2⌋ = M);
* the left-gap crossing (odd end 2+⌊i/2⌋ < g ⇔ i ≤ 2g−5; even ends are at least 2+⌈M/2⌉ ≥ g);
* the two-block missing intervals;
* R3: 5s = L+8 with c = T−2s+4, and 5s = L+7 with c = T−2s+3;
* R3 at L = 1: lengths 1..t, t+1, t+2, t+3..2t+2, 2t+3;
* R4: 5s = L+9;
* F1: missing value h+u+1, π ≥ s (with π = s at h = 1, still to the right of the word), and v − u = 2h+2−π = ⌈h/2⌉.

The y's are end inserts on B at slot 0 (T6a), and the A/B swap gives a > b.

One edge case in the §2 gap count does not hold as written. For M even and j = M/2, the right gap T−j is crossed by
2j+2 brackets, not 2j+3, because e_M does not exist. None of R3, R4 or F1 uses this case: there 2j ≤ M−1 for
L ≥ 3. I recommend adding "2j ≤ M−1" to the statement.

**Independent check.** [`work_bandA/fam_ref.py`](work_bandA/fam_ref.py) builds each chain from the written recipe. It
starts at a 2-dot line: the core is obtained by reverse-peeling end leaves B, A, w, p_1, … from C1 and reversing. It
then checks four things:

* every line is graceful for its induced tree;
* the old dots keep their order;
* each step adds one or two leaves on old vertices;
* the final vertex and edge set is T(a,b,L).

Range: every L ≡ 1 (mod 3) with L ≤ 100, a ≤ 30, b ≤ 12. That is 91 (R3, L = 1) + 637 (R3, L ≡ 7) + 546 (R3, L ≡ 13)
+ 1,248 (R4) + 4,875 (F1) chains, 0 failures. It also ran chains with 215 to 288 dots, for example (45,47,193) in R3
and (2,50,196) in R4. [`fam_extra.py`](work_bandA/fam_extra.py) confirms that the checker rejects two mutants (F1 with
d+1 right x's, R3 with s+1).

**Scope remark on the coverage statement (Observation, not an all-sizes claim).** My recount reproduces "10,092 of
11,396" and the uncovered list (2,6,4), (2,8,4), (1,5,10), (2,10,4), (4,8,4), (1,7,10), but only for **ordered
triples with 1 ≤ a, b ≤ 30**. If a = 0 or b = 0 is allowed (as §4–5 do, for example T(3,0,13)), the open triples
with a, b ≤ 30 and L ≤ 40 number 12,208 ordered, of which 10,720 are covered. The smallest uncovered triple is then
(0,4,4) (11 dots), not (2,6,4); others are (0,6,4) and (0,1,10). The write-up should state the range a, b ≥ 1 or
list these.

## Not refereed here

The negative results of families1 §5 (no chain with B on an end for T(3,0,13), T(5,0,25), …) are exhaustive
computations. I did not re-run them. They are not all-sizes arguments.

## Files

[`work_bandA/band.cpp`](work_bandA/band.cpp) (`g++ -O2 -o band band.cpp && ./band 10`, 12 s),
[`dmine_ref.py 10`](work_bandA/dmine_ref.py) (4 s), [`alpha_ref.py 8 16`](work_bandA/alpha_ref.py),
[`state_ref.py 12`](work_bandA/state_ref.py), [`fam_ref.py 30 100 12`](work_bandA/fam_ref.py) (13 s),
[`fam_extra.py`](work_bandA/fam_extra.py). No binaries are committed.
