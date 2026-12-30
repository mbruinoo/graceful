# What two-leaf (D) moves have in common, read in the triangle

**Result.** A D move is an illegal single insert followed by a repairing one, and the damage done by the illegal
step is counted exactly: removing either leaf of a D pair leaves a line whose lengths are 1..m−1 except for a few
*bands* of consecutive rows shifted down by one, and the number of bands is the number of runs in a two-letter
string read off the rows between the two new cells (§2, checked on all 12,092,588 D moves with n ≤ 13). D moves whose
two intermediates each have **at most one band** (one doubled length, one missing length) are enough: L moves plus
these D moves build every tree on n ≤ 14 from one edge (3,159 of 3,159 at 14), and every D step in the explicit
T(a,b,L) chains of `src/families` and `src/families1` is of this kind (1,323 of 1,323). **Observation (all trees on
n ≤ 14; family chains a, b ≤ 8, L ≤ 25).** Every local shape suggested for D moves dies by n = 7 (§3). No class
"graceful or one defect" gives an induction hypothesis: the existential forms pass but so does the plain L+D class,
so they add nothing; the universal forms die at 4 to 7 dots (§4). **Fails**, smallest counterexamples in §4.

All numbers below come from the programs in this folder (commands in §6). Nothing here is refereed.

## 1. The triangle, and T2 and T4 in it

A line on m dots is one cell per row: row d (bracket length d, d = 1..m−1) has cells 0..m−1−d, and cell (d, a) is
the bracket from slot a to slot a+d. Gap g (0..m, just left of slot g) lies under cell (d, a) iff a < g ≤ a+d, that
is g−d ≤ a ≤ g−1: in every row the cells over g form an interval of length d, the **shadow** of g.

*Insert at gap g.* A chosen cell in the shadow of g moves **up one row, same cell**; a chosen cell right of g (a ≥ g)
moves **one cell right, same row**; a cell left of the shadow stays. The new leaf's bracket drops into the row that
was freed.

*T2 in the triangle.* The insert is graceful iff the chosen cells inside the shadow of g are exactly those of the
top k rows (rows n−k..n−1 on n dots). They all rise one, row n−k is freed, and the new cell goes into row n−k at
cell g (parent to the right) or g−(n−k) (parent to the left).

*T4 in the triangle (insert form).* Two gaps g1 ≤ g2 (equal gaps: two adjacent new slots). A chosen cell rises by
the number of the two shadows it lies in (0, 1 or 2) and moves right by the number of gaps at or left of its start.
Graceful iff the rows below the new short row lie in neither shadow, the rows whose new length exceeds d2 lie in
both, and the rows in between, read upward, form a word in the blocks "1" and "20" (a "20" pair: the lower row
jumps two, the upper stays, so the two swap). The two new cells drop into the two freed rows d1 < d2.
(In peel form this is T4's word in "1" and "02".)

## 2. The intermediate of a D move: a run count (exact)

*Referee note:* two edge cases and the mirror side are written out in [`band_B`](../../tools/meet/referee/band_B.md); on the side that keeps
the long leaf the bands are shifted **up**, not down.

Take a D move by its after-line P′ on n dots, short leaf on slot x1 with bracket d1, long leaf on x2 with d2 > d1.
Write the rows strictly between d1 and d2, read by length, as letters: **s** (a "1" over the short slot x1), **l**
(a "1" over the long slot x2), **B** (a "02" block). Flags as in T5: J = [bracket d1 passes over x2],
I = [bracket d2 passes over x1].

* *Keep the short leaf, remove the long one* (the intermediate is a line of the before-tree plus the short leaf).
  Its lengths are 1..n−2 with δ_A values missing and δ_A doubled, where δ_A = the number of runs of 1s in the string
  **J, then s→0, l→1, B→01**.
* *Keep the long leaf, remove the short one*: δ_B = the number of runs of 0s in **s→1, l→0, B→01, then I**.

Argument (short, not refereed). Removing x2 alone shortens exactly the brackets over x2. By T4 the rows below d1 keep
their lengths, the rows above d2 all drop by one and fill d2..n−2, so the short bracket and the middle rows must fill
d1..d2−1. Each of them stays or drops by one; written in length order, the drops are the string above (J for the short
bracket, 1 for a middle "1" over x2, and for "02" the 0-row stays while the 2-row drops). A row that drops onto a
row that stays collides; a maximal run of drops from p to q collides once (at p−1) and leaves q empty. So the defect
count is the number of runs, and each run is a band of rows p..q shifted down one. The other side is the mirror
argument, with the long bracket on top (it must drop, since d2 is taken from above). Checked: every D move of every
line on n ≤ 13 (12,092,588 moves), 0 disagreements (`dmine.cpp`).

Consequences (from T1, no new search): a D move is **essential** (neither single-leaf order is graceful) iff
δ_A ≥ 1 and δ_B ≥ 1, iff t ≥ 1 or (t, I, J) = (0, 0, 1), which is exactly the T5b condition. Essential moves are
6,507,140 of the 12,092,588 for n ≤ 13; their (δ_A, δ_B) split is (1,1) 4,194,276; (2,1) 365,740; (1,2) 282,622;
(2,2) 1,427,698; the rest larger (largest (5,5), 4 moves).

## 3. Tournament on D moves (triangle coordinates)

Corpus: every D move on every graceful line with after-size n ≤ 13 (exhaustive). "Essential" as in §2; "on a chain"
= the before-line is reachable from one edge by L and D moves (3,957,078 essential moves). Each candidate was tested
on essential moves; the counterexample given is the smallest n, as after-line (a_1, …, a_{n−1}) and leaf slots.

| candidate (one sentence) | result on essential D moves, n ≤ 13 |
|---|---|
| The two new cells are in adjacent rows (d2 = d1+1). | **Fails**, n = 5: 0,2,0,0, leaves 1,3 (5,816,498 of 6,507,140 fail) |
| The two gaps are equal or adjacent. | **Fails**, n = 6: 2,1,2,0,0, leaves 1,4 |
| The two gaps are equal. | **Fails**, n = 5: 0,2,0,0, leaves 1,3 |
| The two leaf brackets are nested. | **Fails**, n = 6: 3,1,2,0,0, leaves 1,2 (crossing 1,824,794; disjoint 491,894) |
| The middle word is a single 02. | **Fails**, n = 5: 0,2,0,0, leaves 1,3; the commonest words are 1111, 111, 11111, then the empty word and 11 |
| Exactly one / at least one 02 block. | **Fails**, n = 5 (same line); 4,802,324 essential moves have no 02 at all |
| Charges are (−1, +1). | **Fails**, n = 6: 0,3,2,0,0, leaves 1,4 (2,843,492 are (−1,+1); up to (−9,9) occur) |
| An intermediate has one defect (one doubled, one missing). | **Fails**, n = 7: 0,4,0,2,0,0, leaves 1,5 (both δ = 2) |
| The intermediate keeping the short / the long leaf has one defect. | **Fails**, n = 7: 0,4,0,2,0,0 (leaves 1,5 / 1,2) |
| Both leaves on one parent. | **Fails**, n = 5: 1,2,0,0, leaves 1,3 |
| t ≥ 1. | **Fails**, n = 6: 3,1,2,0,0, leaves 1,2 (these are the (t,I,J) = (0,0,1) moves) |
| The short leaf is left of the long leaf. | **Fails**, n = 5 (mirror symmetry; half each) |
| The leaves are at most d1 apart. | **Fails**, n = 5: 0,2,0,0, leaves 1,3 |
| An intermediate has no length out of range and at most one missing length. | **Fails**, n = 7 (same as the one-defect line) |
| **D restricted to moves whose two intermediates both have at most one defect (δ_A, δ_B ≤ 1) still builds every tree.** | **Observation, all trees on n ≤ 14**: 551/551, 1,301/1,301, 3,159/3,159 at 12, 13, 14 (L alone: 547, 1,290, 3,122) |
| Same with min(δ_A, δ_B) ≤ 1. | **Observation, n ≤ 14** (weaker than the row above) |
| Every D step in the explicit T(a,b,L) chains has (δ_A, δ_B) = (1, 1). | **Observation**: 538 trees (a ≤ b ≤ 8, L ≤ 25, L ≡ 2 mod 3 and the open L ≡ 1 triples), 1,323 D steps, all essential, all (1,1); words jl…lI, js…sllI and the like, never a B |
| "A D move is an L move on a contracted tree." | not tested: no contraction was found that sends D pairs to graceful lines; the run formula of §2 is the picture I would offer instead |

Lines reachable by L and the restricted D: 2,014,184 (min δ ≤ 1) and 1,767,706 (both ≤ 1) of 8,733,628 at 13,
against 2,504,156 with unrestricted D and 69,270 with L alone; at 14: 10,453,726 and 8,857,408 against 13,964,202.

## 4. The class "graceful or one defect" as an induction hypothesis

Objects: lines of trees whose lengths are 1..m−1 except one missing and one doubled (or none). Variant W1: the
missing length is the doubled one plus 1 (one bracket one row too short; a band of width 1). A step inserts one leaf
anywhere; R = everything reachable from the 2-dot line through the class. In this class an L move is one step and a
D move with a one-defect intermediate is two steps; nothing else is added unless defects are allowed to persist.

A fact that makes the plain class too easy: from any graceful line, an insert at an end gap changes no old bracket,
so it gives at most one defect, on every dot (checked on all lines m ≤ 12, `gtest.cpp`; the argument is that one
sentence). All the content is in the repair step.

| hypothesis, tested for every tree T on m dots and every vertex v | graceful only (L) | plain L+D lines | one defect | one defect, W1 | two defects |
|---|---|---|---|---|---|
| H1: R contains a graceful line of every tree | holds m ≤ 11; **Fails** m = 12 (547 of 551, FINDINGS row 33) | holds m ≤ 14 | holds m ≤ 11 | holds m ≤ 11 | holds m ≤ 8 |
| H2: some X in R(T) has an insert on v staying in the class | **Fails** m = 8 (1 of 115 pairs) | — | holds m ≤ 11 (1,842 of 1,842) | holds m ≤ 11 | holds m ≤ 8 |
| H2g: some X in R(T) has an insert on v landing **graceful** | **Fails** m = 8 | holds m ≤ 11 (1,842 of 1,842) | holds m ≤ 11 | holds m ≤ 11 | holds m ≤ 8 |
| H3: **every** X in R(T) has an insert on v staying in the class | — | — | **Fails** m = 5 | **Fails** m = 4 | **Fails** m = 7 |

Smallest H3 failures (edges as slot pairs, then the blocked dot's slot): one defect, m = 5, edges 0-1 0-2 1-4 2-3,
slot 2 (lengths 1,2,3,1); W1, m = 4, edges 0-1 0-2 1-3, slot 1, and with X graceful already at m = 6, edges 0-2 0-3
0-4 0-5 1-2, slot 3; two defects, m = 7, edges 0-1 0-2 0-3 2-6 3-4 3-5, slot 3. In the one-defect and two-defect
classes no graceful X was ever blocked (m ≤ 11, m ≤ 8), which is the end-insert fact again.

Reading. The existential forms (H1, H2, H2g) are not induction hypotheses: they say something about R(T), which
depends on the whole history, and the plain L+D class already passes H2g, so the defect class buys nothing there.
The universal form H3 would be an induction hypothesis (every build order would stay in the class), and it dies at
4 to 7 dots in every variant; a bigger class (more defects) moves the failure up but is further from graceful.

Big cases (`bigsearch.cpp`, random recursive trees, any waiting vertex next, naive DFS with a node cap, final line
graceful; a miss is the cap, not a counterexample):

| mode | 20 dots (20 trees, cap 2·10^4, 3 starts) | 30 dots (20, cap 5·10^4, 3) | 50 dots (20) | 100 dots (10, cap 3·10^4, 2) |
|---|---|---|---|---|
| G: L only | 16 | 0 | 0 | 0 |
| C: one defect, may persist | 18 | 8 | 0 | 0 |
| C1: W1 defect, may persist | 19 | 4 | 0 | 0 |
| Cimm: one defect, repaired at once (L plus D with a one-defect intermediate) | 20 | 14 | 0 | 0 |
| C1imm: W1 defect, repaired at once | 20 | 8 | 0 | 0 |

So letting a defect persist is worse than repairing it at once; this naive search finds nothing at 50 in any mode
(the main session's search builds 20 of 20 at 50 with L and D, FINDINGS row 39), so these columns rank modes and
say nothing about existence.

## 5. Cleanest true statements, and what a proof would need

1. (§2, argument written, checked n ≤ 13.) For a D pair, the line left by removing one leaf has exactly δ_A (resp.
   δ_B) defects, the number of runs in the s/l/B string; each defect is a band of consecutive rows shifted down by
   one row. A D move is essential iff both counts are positive, iff the T5b condition holds.
2. (Observation, all trees n ≤ 14.) Every tree has a build chain from one edge using L moves and D moves whose two
   intermediates each have at most one band. Equivalently: every tree is reachable through lines that are graceful
   or have one band, where a band is never kept for more than one step.

What a proof of 2 would need, in these terms: a repair rule for one band, i.e. the analogue of T2 for a line with
one band [p..q] shifted down (when does an insert at gap g give a graceful line; by the same forcing as T2 the
shadow of g must hold the top rows plus exactly the band), and an argument that for each tree some leaf pair can
always be removed so that one of the two intermediates has a single band. Neither exists; both are where the next
search should look. The universal hypothesis that would make an induction run (H3) is dead in every form tried.

## 6. Commands

```sh
g++ -O2 -std=c++17 -o dmine dmine.cpp
./dmine 13 1 > out13.txt          # corpus, tournament, histograms, run-formula check (stderr: counts; about 1 min)
./dmine 14 -1                     # buildability with restricted D at 14 (no corpus; about 5 min, about 3 GB)
H2=11 ./dmine 11 -1               # H2g for the plain L+D class
python3 dchains.py 8 25           # D steps in the explicit T(a,b,L) chains
g++ -O2 -std=c++17 -o dclass dclass.cpp
./dclass 9 0; ./dclass 12 1; ./dclass 12 1 1; ./dclass 9 2     # H1 (to MMAX-1), H2, H2g, H3 per class (12 1: about 3 min)
g++ -O2 -o gtest gtest.cpp && ./gtest 12                        # end-insert fact
g++ -O2 -o bigsearch bigsearch.cpp
./bigsearch G 20 20 1 20000 3     # modes G C C1 Cimm C1imm; 30/50: ./bigsearch MODE N 20 2 50000 3; 100: ./bigsearch MODE 100 10 3 30000 2
```
