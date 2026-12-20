# Why single peels get stuck, and why the two-leaf peel fixes it

Lines are graceful lines on m dots (slots 0..m-1, bracket lengths 1..m-1 once each, a tree).
All lines enumerated by `lines.py` (counts 1, 2, 4, 12, 40, 164, 752, 4020, 23576 for m = 2..10).
Every number below comes from the script named next to it. Items (b) and (c) and the rule of FINDINGS row 26 were
refereed on 20 Dec 2026 by two independent referees (tree_A, tree_B); their verdicts and the written-out arguments are
in [`tools/meet/PROOFS.md`](../../tools/meet/PROOFS.md) (T1, T4, T5, T5b). The rest has not been refereed.

**Definitions used for every count here** *(corrected after referee report, 20 Dec 2026)*. A line on m dots is *stuck* if no single leaf peels
from it (lifting any one leaf out and closing the gap never gives a graceful line). Every count is **per size m**,
over all graceful lines on exactly m dots, mirror images counted separately (no reduction to mirror classes). With
these definitions `stuck.py` gives stuck counts 0, 0, 2, 4, 30, 166, 1110, 7558 for m = 3..10, and the leaf-pair
count 218,864 is the number of unordered pairs of leaves over the 23,576 lines on exactly m = 10 dots (111,410
leaves at m = 10). Referee tree_A reported stuck counts 2, 6, 36, 202, 1312, 8870 for m = 5..10, 132,526 leaves
"at m = 10" and 298,544 pairs. The stuck and leaf numbers are the same data counted **cumulatively** over all sizes
up to m: 2 = 0+0+2, 6 = 2+4, 36 = 6+30, 202 = 36+166, 1312 = 202+1110, 8870 = 1312+7558, and
132,526 = 2 + 4 + 10 + 34 + 124 + 582 + 2944 + 17,416 + 111,410 (leaves on m = 2..10). The cumulative pair count by
the same definition is 255,297 (m = 2..10), not 298,544; that last number was not reproduced here and its definition
is unknown. Mirror classes are not the cause (stuck mirror classes are 1, 2, 15, 83, 555 for m = 5..9).

## 1. Results

**(a) Charge picture of stuckness.** Give each leaf the *excess* e = c(x) + d − (m−1), where x is its slot,
d its bracket length and c(x) the number of brackets passing over x. A single peel needs e = 0 (row 26:
the brackets over x must be exactly the m−1−d longest). Up to m = 7, e = 0 is also sufficient; from m = 8
it is not (24 leaves at m = 8 with e = 0 that do not peel). A stuck line is one where every leaf is charged
(e ≠ 0) or neutral in the wrong place. Status: Observation for the counts (all lines m ≤ 10, `excess.py`).

**(b) Exact two-leaf rule.** Two leaves with bracket lengths d1 < d2 at slots x1 (short) and x2 (long) peel
together exactly when
  1. every bracket shorter than d1 passes over neither slot,
  2. every bracket longer than d2 passes over both slots,
  3. the brackets of lengths d1+1, ..., d2−1, read in increasing length, pass over the two slots in counts
     forming a word made of blocks `1` and `02` (a `02` block: length v over neither slot, length v+1 over both;
     after the peel the two swap order, v stays and v+1 becomes v−1).
Argument (not refereed): removing the two slots shrinks a bracket by k ∈ {0,1,2}, the number of the two slots
it passes over; the result is graceful iff the m−3 shrunk lengths are 1..m−3. Going up from length 1, each
length v < d1 is forced to keep its value (all smaller targets are taken and shrinking only lowers it). Then
target d1 can only come from d1+1 with k = 1, or from d1+2 with k = 2, and in the second case d1+1 must take
target d1+1, i.e. k = 0; repeat from the next free target. This gives the block word up to d2−1. The lengths
above d2 then face targets d2−1..m−3, one each, and the same forcing gives k = 2 for each. Conversely the
conditions give distinct shrunk lengths 1..m−3. Status: Observation (argument written here, not refereed;
0 disagreements with the direct test over every leaf pair of every line on m = 4..10 dots, 218,864 pairs at
m = 10 alone, `rulecheck.py`). *(corrected after referee report, 20 Dec 2026)* The earlier wording "all 218,864 leaf pairs of all lines m ≤ 10" gave the
m = 10 count as if it were the total. Two referees, no gap found in the argument (tree_A, tree_B; written out in
[`tools/meet/PROOFS.md`](../../tools/meet/PROOFS.md) T4).
The monotone version (every middle bracket over exactly one slot) is wrong from m = 7 (14 pairs; `dblrule.py`,
`dblexc.py`).

**(c) Double peel = cancelling two opposite charges.** For a pair satisfying (b), let t = (number of middle
`1`s lying over the long leaf's slot) + (number of `02` blocks). Then
  e(short leaf) = −t − [long leaf's bracket misses x1],   e(long leaf) = t + [short leaf's bracket passes over x2].
So e1 ≤ 0 ≤ e2 and e1 + e2 ∈ {−1, 0, 1}. Single peels need t = 0 and the indicator conditions; the two-leaf
peel only counts crossings and does not care which of the two slots a middle bracket covers. Every two-leaf
peel of a stuck line has t ≥ 1, or t = 0 with both indicators 1, that is: the long leaf's bracket misses x1 **and**
the short leaf's bracket passes over x2. *(corrected after referee report, 20 Dec 2026)* The earlier gloss "(each leaf bracket 'interlocked' with the
other leaf's slot)" was wrong: with both indicators 1 only the short leaf's bracket covers the other leaf's slot;
the long leaf's bracket misses x1. Counts in `tdist.py` (m = 10: 862 of the second kind, 6,346 of the first).
Status: the formula follows from (b) by counting; two referees, no gap found (tree_A, tree_B). The dichotomy has a
short proof, written independently by both referees: if t = 0 and the long bracket passes over x1, the short leaf
peels alone by the bracket rule; if t = 0 and the short bracket misses x2, the long leaf peels alone; a stuck line
allows neither ([`tools/meet/PROOFS.md`](../../tools/meet/PROOFS.md) T5b; status there: argument written by both
referees independently). The counts 862 and 6,346 remain Observations (all stuck lines m ≤ 10).

**(d) The lab: the stuck 5-path line** 0-3, 0-4, 1-2, 2-4 (path 1-2-4-0-3). Leaf at slot 1 has d = 1, c = 2,
e = −1: bracket [2,4] (length 2) should pass over it and does not. Leaf at slot 3 has d = 3, c = 2, e = +1:
the same bracket [2,4] passes over it and should not. One bracket of middle length is "filed on the wrong
leaf" (t = 1). Removing both slots: [0,4] passes over both (4 → 2), [2,4] over one (2 → 1); the result is the
3-dot line with brackets 0-2, 1-2. The double peel works because it only needs [2,4] to cover one of the two
slots, whichever.

**(e) Period 3 for D(1,1) plus a path of L edges (the spider with legs 2, 2, L), and the seed 5.**
*Fold line* (`fold.py`): B, A, then the odd leg vertices p1, p3, ... left to right with A's leaf a inserted at slot
s, then the even leg vertices descending, then w, b. The leg zigzags through consecutive lengths and skips
exactly one, when its left run jumps over slot s; the skipped length is (n−s) − s, and it must equal A–a = s−1.
So n = 3s − 1: the fold exists exactly when n = L+5 ≡ 2 (mod 3), i.e. L ≡ 0 (mod 3). For those L it peels to
one edge by single peels. Checked L ≤ 30: the fold is graceful for L ≡ 0 only, and reducible each time.
The mechanism for the 3: the leaf's bracket grows by 1 per slot, the fold's skip shrinks by 2 per slot.
*Wrap line* (`wrap.py`): put the stuck 5-path line on five consecutive slots with w at an end and wind the leg
around it as a zigzag (lengths 5, 6, ..., n−1). Graceful for every L, and single peels from it reach only the
stuck 5-dot line (checked L ≤ 25). So the seed is at most 5 for every L, and is 2 whenever L ≡ 0 (mod 3).
Matches the table of `src/peelcore` (2 at L = 15, 18, 21, 24; 5 at the other L from 13 to 24).
Status: Observation (constructions checked as stated; the fold's length count is a complete argument for
gracefulness, not refereed). *Not explained:* why no single-reducible line exists for L ≡ 1, 2 once L ≥ 13;
that rests on the exhaustive search of row 34, L ≤ 24.

## 2. Killed candidates

* "Every line has a leaf with e ≤ 0 and a leaf with e ≥ 0": Fails, smallest m = 8 (6 lines; `signs.py`).
* "Every line has a single or a two-leaf peel": Fails, smallest m = 7 (2 stuck lines with no two-leaf peel,
  excess pattern (−1, −1, 2); `signs.py`).
* A linear invariant mod 2 or mod 3 that is constant on all single-reducible lines of a size but not on all lines,
  built from Σ a^i b^j over brackets (i+j ≤ 3), Σ slot^i over leaves and over degree-2 dots (i ≤ 2), and the
  numbers of dots of degree 1, 2, 3: none exists for 6 ≤ m ≤ 10 (`invsearch.py`). Single-reducible lines:
  2, 4, 10, 26, 76, 224, 694, 2148 for m = 3..10.
* e = 0 as the whole single-peel rule: Fails at m = 8 (24 neutral leaves that do not peel).

## 3. Not done

* An invariant that explains stuckness globally (per tree, not per line): none found; (a)–(c) explain it per line.
* The non-existence half of the period 3; the analogous fold for D(2,2) with a path (period 3 at L = 15, 18).
* Why seeds of 3 and 4 dots never occur: all 3- and 4-dot lines peel (`stuck.py`: stuck counts 0, 0, 2, 4, 30,
  166, 1110, 7558 for m = 3..10), which explains the absence directly.

## Scripts
`lines.py` enumeration and peel tests · `stuck.py` stuck counts · `excess.py` leaf excess · `signs.py` sign
tests · `dblrule.py`, `dblexc.py` monotone rule and its exceptions · `rulecheck.py` exact two-leaf rule and the
excess formula · `tdist.py` (t, indicators) for stuck lines · `fold.py`, `wrap.py` the spider family ·
`invsearch.py` linear invariant search. All run in seconds with `python3 <script> 10` (fold 30, wrap 25).
