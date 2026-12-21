# Referee report B: bandfix, dmine, dectree/alphabet, families1

**Result.** None of the all-sizes arguments in the four write-ups is false. Ten of the eleven items are complete as
written: B1 to B5, the top-band corollary, the essential-move criterion, the stable rows of the colour tree, the
first red in row 4, partition sufficiency, and the R3 / R4 / F1 chain families. The remaining item, the run-count
formula of `src/dmine`, is also correct. It needs two edge cases and the mirror side written out, and its phrase
"bands shifted down by one" is wrong for one of the two halfway lines: there the bands are up bands. Both points are
fixed below in a few lines. I wrote my own brute-force checks for every item. They gave 0 disagreements over the
ranges in the table. Those ranges are computer checks only; the all-sizes status rests on the arguments.

Referee B. Work files: [`work_bandB/`](work_bandB/). I did not open `band_A.md` or `work_bandA`. Earlier items T1,
T2, T4 and T5b of [`../PROOFS.md`](../PROOFS.md) were used where noted.

| # | item | source | verdict | own check (independent code) |
|---|---|---|---|---|
| 1 | Sorted-matching lemma | `src/bandfix/WRITEUP.md` §1 | NO GAP FOUND | every insert of every one-band line, n ≤ 10 |
| 2 | B1: down repair | bandfix §2 | NO GAP FOUND | every insert of every down-band line, n ≤ 10 |
| 3 | B2: up repair | bandfix §2 | NO GAP FOUND | every insert of every up-band line, n ≤ 10 |
| 4 | B3: offset rule | bandfix §1–2 | NO GAP FOUND (wording nit on ties) | follows from item 1; same run |
| 5 | B4: down creation | bandfix §2 | NO GAP FOUND | every insert of every graceful line, n ≤ 10 |
| 6 | B5: up creation | bandfix §2 | NO GAP FOUND | same run as item 5 |
| 7 | A band touching the top can never be repaired (and top-row repairs never occur) | bandfix §2–3 | NO GAP FOUND | every insert of every top-band line, n ≤ 10: 0 repairs |
| 8 | Run-count formula for the two halfway lines of a D move | `src/dmine/WRITEUP.md` §2 | GAP (edge cases, mirror side, wrong band direction on one side), REPAIRED | every D move, after-size n ≤ 12 (1,856,116 moves) |
| 9 | Essential iff δ_A, δ_B ≥ 1 iff the T5b condition | dmine §2 | NO GAP FOUND | same run |
| 10 | Row k of the colour tree is the same for all m ≥ 2k−1 | `src/dectree/alphabet/WRITEUP.md` §2 | NO GAP FOUND | rows k ≤ 7, all m ≤ 17 |
| 11 | First red in row 4 for every m ≥ 6 | dectree §2 | NO GAP FOUND (m ≥ 7 argued; m = 6 is a finite check, redone by hand) | m = 3..15 |
| 12 | The partition is a sufficient state | dectree §1 | NO GAP FOUND (argued for all m; only the minimality part is an Observation) | every green node, m ≤ 9 |
| 13 | Core C1(M) and the two-block count | `src/families1/WRITEUP.md` §2 | NO GAP FOUND (one side condition to add, unused by the families) | via 14–16 |
| 14 | R3: L ≡ 7, 13 (mod 15) and L = 1, all a, b | families1 §3 | NO GAP FOUND | all a, b ≤ 25, L ≤ 100, plus chains of 570 and 617 dots |
| 15 | R4: L ≡ 1 (mod 15), L ≥ 16, a or b even | families1 §3 | NO GAP FOUND | same, plus a 455-dot chain |
| 16 | F1: L ≡ 1 (mod 3), L ≥ 4, a or b ≥ d with the parity of d | families1 §3 | NO GAP FOUND | same, plus chains of 421 and 555 dots |

---

## bandfix

Setting as in the write-up. A line has n dots and lengths ℓ. A *down band* (D < M) means D is doubled and M is
missing. An *up band* has D > M. An insert at gap g adds 1 to every bracket over g (the shadow). The new bracket has
length e.

### 1. Sorted-matching lemma

**Claim.** Order the old brackets by length, putting a shadowed bracket above an unshadowed one of equal length.
Then the new lengths ℓ_i + c_i are still in order. So the new multiset is T exactly when c_i = t_i − ℓ_i for every
rank i.

**Check.** If ℓ_a < ℓ_b then ℓ_a + c_a ≤ ℓ_b ≤ ℓ_b + c_b. On a tie the unshadowed bracket comes first, and
ℓ + 0 ≤ ℓ + 1. Two sorted lists are equal as multisets exactly when they agree rank by rank. The ranks depend on the
shadow through the tie rule. That is harmless: the statement is about a given shadow. **NO GAP FOUND.**

### 2. B1 (down repair)

**Claim.** D < M. The insert gives a graceful line on n+1 dots exactly when the shadow is one of the two D-brackets,
plus every bracket of length D+1..M−1, plus the k longest brackets (lengths n−k..n−1) for some k with n−k ≥ M+1, and
e = n−k.

**Check.** The sorted old lengths are ℓ_i = i, except ℓ_i = i−1 on ranks D+1..M. The target is t_i = i for i < e
and t_i = i+1 for i ≥ e. On a band rank, c_i = t_i − i + 1 ∈ {1, 2}, so t_i = i, i < e and c_i = 1. This holds for
all band ranks, so e ≥ M+1. Off the band, c_i = [i ≥ e], and that is 0 on ranks ≤ D because e > D. Rank D has c = 0
and rank D+1 has c = 1, so exactly one D is shadowed, and the tie rule puts it on rank D+1, as it should. The
converse is a direct count: the new lengths are 1..D, D+1..M, M+1..n−k−1, then n−k (the new bracket), then
n−k+1..n. **NO GAP FOUND.**

### 3. B2 (up repair)

**Claim.** D > M. The line is graceful exactly when e ≤ M and the shadow is every bracket of length ≥ e, minus the
lengths M+1..D−1 and minus one D.

**Check.** ℓ_i = i+1 on ranks M..D−1, which hold lengths M+1..D, one D among them. There c_i = t_i − i − 1 ∈ {−1, 0}
forces c_i = 0 and t_i = i+1, so i ≥ e on all these ranks, which gives e ≤ M. Off the band, c_i = [i ≥ e]. Rank D−1
holds the unshadowed D and rank D the shadowed one, which fits the tie rule. The converse is a direct count.
**NO GAP FOUND.**

### 4. B3 (offset rule)

**Claim.** With o_i = ℓ_i − i and r the rank of the new bracket: below r a shadowed row gains 1 and an unshadowed
row keeps its offset; at or above r a shadowed row keeps its offset and an unshadowed row loses 1.

**Check.** Old rank i becomes new rank i (if below r) or i+1 (if at or above r), by item 1. The rest is arithmetic.
Nit: when e ties with a new old-length, r is not unique. The rule holds for either choice. **NO GAP FOUND.**

### 5–6. B4, B5 (band creation from a graceful line)

**Claims.** B4: the new line has a down band (D, M) exactly when the shadow is {lengths ≥ e} minus {D..M−1}, with
e ≤ D < M ≤ n. B5: it has an up band (D, M) exactly when the shadow is {lengths ≥ e} together with exactly one
block M..D−1 below e, with M < D ≤ e.

**Check.** Start from ℓ_i = i and remove e from the target multiset U = {1..n} + D − M.

* B4, down. If D < e < M or e > M, the two D's sit on ranks D and D+1 of the target, so c_{D+1} = −1. That is
  impossible, so e ≤ D. With e < D, reading c_i off gives the shadow {e..D−1} ∪ {M..n−1}. With e = D it gives
  {M..n−1}. Both match the claim.
* B5, up. If e < M or M < e < D, some rank needs c = 2, so e ≥ D. Reading c_i off gives the shadow
  {M..D−1} ∪ {e..n−1}.
* Converses: direct count.

**NO GAP FOUND** for either.

### 7. Corollary: a band touching the top cannot be repaired

**Claim.** If the down band has M = n−1 (the longest length is missing), no insert gives a graceful line. So a walk
whose band always touches the top builds only what graceful single inserts build. The same holds for walks whose
repair puts the new bracket in the top row.

**Check.** By B1, e ≥ M+1 = n, so e = n. A bracket of length n on n+1 dots joins the two end slots, so the new leaf
is at an end gap, whose shadow is empty. But B1's shadow contains a D-bracket. An up band cannot miss n−1, because
then D > n−1. For the walk statement: every band segment of a walk must end in a band-to-graceful step, and that step
is impossible. So no successful walk ever contains a band. For top-row repairs, e = n is impossible for down bands
(as above) and for up bands (B2 needs e ≤ M < n). **NO GAP FOUND.**

**Own check** (`check_bandfix.py`, shared code: none with `src/bandfix`). I enumerated every one-band line on
n ≤ 10 dots by backtracking over the length multiset, with union-find for acyclicity, and every graceful line on
n ≤ 10. For every insert (every gap, every parent) I computed the new lengths and compared them with the predicate
in B1/B2 (one-band lines) or B4/B5 (graceful lines, classified as graceful / down / up / other). I also checked the
sorted-order property of item 1 for every gap. At n ≤ 9: 15,853,552 down-band inserts and 1,798,324 up-band inserts,
of which 39,394 and 35,108 repair, all predicted. Of these, 7,269,976 are top-band inserts, with 0 repairs. There
were 427,278 inserts on graceful lines (199,874 make a down band, 57,166 an up band), 0 disagreements.
At n ≤ 10, cumulative: 159,063,872 down-band and 17,050,044 up-band inserts, with 270,616 and 237,510 repairs, all
predicted. Of these, 70,923,456 are top-band inserts, with 0 repairs. There were 3,020,638 inserts on graceful lines
(the same total as T2's test in `PROOFS.md`): 1,291,482 make a down band and 371,450 an up band, 0 disagreements.

---

## dmine

### 8. Run-count formula

**Claim (§2).** Let P′ be a graceful line on n dots with a two-leaf pair: the short leaf on x1 has bracket d1, the
long leaf on x2 has d2 > d1, and removing both leaves gives a graceful line (T4). Removing only the long leaf leaves
lengths 1..n−2 with δ_A values doubled and δ_A missing, where δ_A is the number of runs of 1s in the word
J · (s→0, l→1, B→01). Removing only the short leaf gives δ_B, the number of runs of 0s in (s→1, l→0, B→01) · I.
§5 and the intro add: "each defect is a band of consecutive rows shifted down by one row".

**Check, side A (keep the short leaf).** Removing x2 shortens exactly the brackets over x2. By T4, rows below d1
are untouched and rows above d2 drop to fill d2..n−2. So the short bracket and the middle rows (lengths d1..d2−1)
must land in d1−1..d2−1. A row drops exactly when it is over x2: J for d1, 1 for "l", 0 for "s", and 0 then 1 for a
"02" block. A maximal run of drops from p to q makes p−1 doubled and q missing. The written argument leaves out two
edge cases:

* *p = d1* (that is, J = 1). The collision at d1−1 needs a row of length d1−1, so d1 ≥ 2. This holds: a bracket of
  length 1 passes over no slot, so J = 1 forces d1 ≥ 2.
* *q = d2−1.* d2−1 is then missing, because the rows above d2 fill only d2..n−2. If d2 = n−1, it is missing as the
  top of 1..n−2.

Runs are separated by at least one stay, so the doubled values are distinct, the missing values are distinct, and no
doubled value equals a missing one. So the line has exactly δ_A bands. Each band has doubled p−1 below missing q.
That is a down band in bandfix's convention, as claimed.

**Side B (keep the long leaf).** The write-up only says "mirror argument". Written out: removing x1 shortens exactly
the brackets over x1. Rows below d1 are untouched, rows above d2 drop into d2..n−2, and d1 is vacated. The middle
rows and the long bracket (lengths d1+1..d2) stay or drop; a row drops when it is over x1: "s" → 1, "l" → 0,
"02" → 0 then 1, and the long bracket → I. Take a maximal run of stays p..q.

* p−1 is missing. Either p−1 = d1, which is vacated, or row p−1 dropped to p−2.
* q is doubled. Either q < d2 and row q+1 drops onto q, or q = d2 (I = 0) and row d2+1 drops onto d2. This needs
  d2 < n−1. That holds: if d2 = n−1, the long bracket joins slots 0 and n−1, which are x2 and its parent, so x1 is
  strictly inside, and I = 1.

So δ_B is the number of runs of 0s, as claimed. But each band here has the doubled value q **above** the missing
value p−1. In bandfix's convention that is an **up** band (ranks p−1..q−1 carry lengths p..q), not a band "shifted
down by one". The intro and §5 item 1 of `src/dmine/WRITEUP.md` should say: down bands on the side that keeps the
short leaf, up bands on the side that keeps the long leaf. The counts and the essential-move criterion are
unaffected. bandfix already handles both directions (B1, B2), so nothing downstream breaks.

**Verdict: GAP (edge cases unstated, side B not written, band direction misstated on side B), REPAIRED** by the two
paragraphs above. The formula itself is correct for all n ≥ 3.

### 9. Essential iff T5b condition

**Claim.** A D move is essential (neither single-leaf order passes through a graceful line) iff δ_A ≥ 1 and
δ_B ≥ 1, iff t ≥ 1 or (t, I, J) = (0, 0, 1).

**Check.** The two orders pass through the side-A and side-B lines, and the second step of each is graceful because
P′ is. So "essential" means δ_A ≥ 1 and δ_B ≥ 1. δ_A = 0 means the side-A word has no 1, that is J = 0 with no l and
no B, that is t = 0 and J = 0. δ_B = 0 means t = 0 and I = 1. The negation of these two is t ≥ 1 or
(t = 0, J = 1, I = 0), which is the T5b condition of [`../PROOFS.md`](../PROOFS.md). **NO GAP FOUND.**

**Own check** (`check_dmine.py`). For every graceful line on 3 ≤ n ≤ 12 dots, every leaf pair whose removal is
graceful, I parsed the T4 word into s, l, B independently and built both words. I compared the run counts with the
actual defect counts of both halfway lines, compared the predicted band endpoints on side A, and compared
essentiality with the T5b condition. That covered 1,856,116 D moves (934,518 essential), with 0 disagreements.
Band direction, n ≤ 10: 31,558 side-A bands, all down; 30,260 side-B bands, all up.

---

## dectree/alphabet

### 10. Stable rows

**Claim.** For m ≥ 2k−1, the colour string of row k (decision-tree order) does not depend on m.

**Check.** Bracket j (length m−j) starts at a ∈ {0..j−1} for every m, so the node labels (a_1..a_k) and their order
do not depend on m. The left foot is a ≤ k−1. The right foot is m−1−b with b = j−1−a ≤ k−1. For m ≥ 2k the two
foot sets are disjoint. For m = 2k−1 they share only slot k−1, and only bracket k can touch it: as a left foot it
needs a = k−1, as a right foot it needs b = k−1, and both force j = k. So that slot has degree ≤ 1 in rows 1..k and
lies on no cycle. Hence a set of rows 1..j (j ≤ k) contains a cycle on the line exactly when its cells contain a
cycle in the row/column grid. There are no multi-edges, because different brackets lie on different antidiagonals.
The colours (green, red, black) are determined by which prefixes contain a cycle. **NO GAP FOUND.**

### 11. First red in row 4 for every m ≥ 6

**Check.** For m ≥ 7, rows 1..4 are stable. A grid cycle has at least 4 cells on distinct antidiagonals. A 4-cycle
needs four distinct sums with (a1+b1)+(a2+b2) = (a1+b2)+(a2+b1), which is impossible inside {0,1,2}. So rows ≤ 3 are
red-free. Row 4 has a red, for example cells (0,0), (0,1), (2,0), (2,1) with sums 0, 1, 2, 3. "Exactly 2 reds"
follows: sum 0 forces (0,0), and the opposite corner is (1,2) or (2,1).

m = 6 is not in the stable range for row 4; the write-up takes it from computation. By hand: rows 1..3 are stable
for m ≥ 5, so they are red-free. Row 4 has a red: brackets (0,5), (1,5), (0,3), (3,5) close 0–5–3. The m ≥ 6 bound
is not sharp: m = 5 also has its first red in row 4 (= m−1, as the write-up says). **NO GAP FOUND.**

### 12. Partition as sufficient state

**Claim.** Below a green node in row k, the coloured subtree depends only on the partition of slots into components.

**Check.** By induction down the rows. A child's colour is red exactly when its bracket's feet lie in one block.
Otherwise it is green, and its partition is the old one with two blocks merged. Below red or black, everything is
black. So the partition (with k and m) determines everything below. **NO GAP FOUND.** Note on status words: the
write-up labels item 1 "Observation (m ≤ 13)" as a whole. Sufficiency is argued for all m. Only minimality ("nothing
smaller") is the Observation.

**Own checks** (`check_dectree.py`, `check_partition.py`). For rows k ≤ 7 and every m ≤ 17 with m ≥ 2k−1, row k's
colour string agreed with m = 2k−1. At m = 2k−2 it differed, for every k = 2..7. The green/red counts were 2/0,
6/0, 22/2, 100/10, 536/64, 3352/400. The first red row is 3 at m = 4 and 4 at every m = 5..15. Row 4 has 6 reds at
m = 6 and 2 for m ≥ 7. Every green node at m ≤ 9 was checked: equal partitions in a row gave identical coloured
subtrees. The number of distinct subtrees also equalled the number of partitions in every row (consistent with the
minimality Observation). The state counts matched the write-up's table at m = 8, 9.

---

## families1

### 13. Core and two-block count

**Check.** C1(M): odd q_i on slots 2..1+⌈M/2⌉ and even q_i on 2+⌈M/2⌉..T, so the slots are contiguous and disjoint.
e_i has length T−2−i in both parities, so the lengths are 1..T. A left gap g with 2 ≤ g ≤ 2+⌈M/2⌉ is crossed by
B–w, A–w, and the e_i whose odd foot 2+⌊i/2⌋ is below g, that is i ≤ 2g−5. That gives 2g−2, the top set. A right
gap c = T−j is crossed by e_i exactly when the even foot T−⌈i/2⌉ ≥ c, that is i ≤ 2j.

**Side condition to add:** "the 2j+3 longest" needs 2j ≤ M−1. For M even and j = M/2, every bracket is crossed and
the count is M+2. No family uses this case: R3 and R4 have 2j ≤ M−1 for all L ≥ 3. Two blocks of t leaves at gaps
crossed by the k_1 < k_2 longest brackets leave the missing intervals [T−k_2+1, T−k_2+t] and
[T−k_1+t+1, T−k_1+2t], as written. **NO GAP FOUND** (nit as stated).

### 14. R3

**Check.** L ≡ 7 (mod 15):

* s = (L+8)/5 is an integer. k_y = 2s−2 < k_x = 4s−5.
* The y's on slots s..s+t−1 have lengths s.., which equal T−k_x+1 because 5s = L+8.
* The x's on slots c+t.. (hub A on slot 1) have lengths c+t−1.., which equal T−k_y+t+1 because c = T−2s+4.
* Range: 2j = (4L−8)/5 ≤ L−1, and c = (3L+14)/5 ≥ 2+⌈L/2⌉ for L ≥ 7.

L ≡ 13 (mod 15) works the same way with 5s = L+7, j = (2L−1)/5, c = (3L+11)/5. For L = 1 the five length ranges
cover 1..2t+3. The core is built by end inserts. B stays on slot 0, so the extra y's are end inserts. Swapping
A and B handles a > b. **NO GAP FOUND.**

### 15. R4

**Check.** 5s = L+9, so the left x-block's lengths s−1.. = T−4s+6 = T−k_2+1. The right block gives
c+t−1 = T−2s+3+t = T−k_1+t+1. Range: 2j = (4L−4)/5 ≤ L−1 and (3L+12)/5 ≥ 2+⌈L/2⌉. This gives every even a,
including a = 0, with any b. Swapping the names covers b even. **NO GAP FOUND.**

### 16. F1

**Check.** h = (L−1)/3, M = 3h, s = h+2 is a left gap (2s−5 = 2h−1 ≤ 3h−1).

* Step 1 count: 1..h, h+1..h+t, h+1+t..3h+2+t.
* Word x^u p_L x^v: the only missing length is h+u+1.
* q_{3h} sits on π = 2+(3h−1)/2 (h odd) or 3h/2+2 (h even). In both cases π ≥ s, so it is right of the word. The
  p_L bracket is π+v−h−1, and v−u = 2h+2−π = ⌈h/2⌉ = d.
* Steps 2 and 3 keep this form with u = 0, 1, 2, …, so a = d+2u. Step 4 is end inserts on B.

**NO GAP FOUND.**

**Own check** (`check_families1.py`, written from the text of §2–3 only). The core is built step by step by
alternating end inserts plus A and B on slot 0, and the slot layout is asserted. Blocks are placed by "just before
core dot g". Every step is checked graceful (two-leaf steps: before and after). The final edge set is compared with
T(a,b,L) by vertex names.

* All 10,092 covered open triples with 1 ≤ a, b ≤ 30, L ≤ 40 were built (R3 4,884, F1 3,944, R4 1,264). The
  coverage predicate gives exactly 10,092 of 11,396. The smallest uncovered triples are (2,6,4), (2,8,4), (1,5,10),
  (2,10,4), (4,8,4), as written.
* Each family on its whole claimed range, 0 ≤ a, b ≤ 25 and L ≤ 100: 14,560 chains, all clean.
* Large chains: R3 (60,200,307) with 570 dots and (150,151,313) with 617 dots; R4 (120,31,301) with 455 dots;
  F1 (110,7,301) with 421 dots and (53,300,199) with 555 dots. All clean.
* Negative control: the R4 recipe at L = 19, 22, 25, 28 (outside its class) fails at the first step, as it should.

The negative results of §5 (no chain with B on an end for T(3,0,13), …) are exhaustive-search claims, not all-sizes
arguments. I did not re-run them.

---

## What is argued for all sizes, and what is only computed

* All sizes (verdicts above): items 1–7, 8 (with the repair), 9, 10, 12, 13–16, and item 11 for m ≥ 7. m = 6 of
  item 11 is a single finite case, done by hand above.
* Computer only (not refereed here as theorems):
  * bandfix §3: the normal forms built every tree on n ≤ 16 (Observation).
  * dmine §2–4: the move counts, the n ≤ 14 buildability, and the tournament.
  * dectree: minimality of the partition (Observation, m ≤ 13); the counts and staircase statements of §3–4.
  * families1: the coverage numbers and the §5 negatives.
