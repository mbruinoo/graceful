# Referee A: the exact finish without leaves, and the fan (31 Dec 2026)

Page: `src/blurred/PATHLIKE.md` §4 (Theorem 5) and §4.1 (Lemma 6). Theorem 1 of the finish is taken as Proved.
Own programs: `work_path_finish/` (`chk.py`, `s3.py`, `s4.py`, `fan.py`).

## Theorem 5: stands with these words

The mathematics about the three sets A, Y, D holds. No step broke.

**Words needed.**
1. *It is a statement about three independent random sets, not yet about a tree.* In a labelling, a−h and a+h are
   numbers of placed nodes, so they must not be in Y. The theorem does not ask this, and its random sets do not
   satisfy it: for each a in A, a+h is in Y with chance at least τ/100, independently for different a, and |A| is of
   order τn, so with probability 1−o(1) some neighbour's number is also a "free" number. Conditioning on no
   collision is not harmless: it moves the sums in (S1) by about τ, far above P^(−10). Suggested sentence:
   "This matches A, Y, D as sets; that a placing delivers such sets with a±h outside Y is not shown."
   (The leaf theorem likewise does not ask that A and Y be disjoint.)
2. As written, "with probability 1−o(1): if |A|=|Y|=|D| ..." is empty, because the sizes are equal with probability
   o(1). Meant and proved: with probability 1−o(1) the sets pass (S1)–(S4); then Theorem 1 applies if the sizes are
   equal and the sum is even. (Theorem 2 of the finish has the same wording.)
3. "All remaining numbers and lengths" (§0, §4): only lengths from 3h on, in pairs r−h, r+h.

**Checks.**
* Two lengths r±h for y on either side of c: right. Good r: r−h = r'+h forces r−r' = 2h, so only one is good; every
  length from 3h on occurs. Program h = 1 to 60: yes. Two neighbours differ from y as r ≥ 4h.
* (S1): all three means are exactly 1. d/n at h = 5, 50: at least 0.248 for slots and numbers, 0.998 to 1.99 for r;
  so the bounds on w hold for large n. Concentration as for leaves.
* (S2): holds (a, y, r all even, r good).
* (S3): all rows, and the exchanged ones, by program, N = 1000h, h = 5, 13, 50, about 50 to 75 given values per kind
  (ends, middle, several residues mod 4h, random), slots in [h, N−h], lengths good. Smallest share of parameter pairs:
  slot-slot 0.23, slot-number 0.056, slot-length 0.23, two lengths 0.49, two numbers 0.23, number-length 0.23.
  Constant in h. Second row: the bound 1/4 for |p−q| is right (triangle density, worst arc has mass 1/4).
  The "lose 2h" is needed for f' as a slot and is harmless.
* (S4): the overlap computation is right (bad residue 2h if g+t > 0, 0 if g+t < 0), g_i is evenly spread, and
  40·1/500 is a valid union bound for large h. Program, 40 members (random, ends, middle, one residue mod 8h,
  residues spread): share of pairs good for all 40 members at least 0.77 at h = 50 and 0.39 at h = 13 for the worst
  lists tried. At h = 5 it can be 0: forty members cover all residues mod 8h, so some g_i hits the bad residue. That
  is a small-size effect (the union bound is 1−80/(4h)), not a gap.
* Theorem 1's other needs: numbers in [0, n−1] with the same n; one waiting node per centre (two would close a
  4-cycle), so "at most P at a number" holds; a centre may equal a free number in the abstract matching; the parity
  is that of the abstract triple (a, y, r), and a+y+r is always even. Right: the real lengths r±h play no part.

**(5) Paths.** Consecutive waiting nodes may share a neighbour: their centres are then 2h apart. But along a run
"placed, waiting, placed, waiting, ..." the placed numbers move by ±2h, stay in one class mod 2h and are distinct,
so a run has at most about N/(2h), here about 500, waiting nodes. So waiting nodes must be sprinkled in short runs,
and such centres are not the independent random A of the theorem.

**The sketch "what is left over": not believable as written, though the idea may be.** The node with neighbours x, z
that takes ℓ₁ and s must sit on one particular number (x±ℓ₁ = z±s), which must be free; and moving a loose node
frees its number and its two old lengths. The sketch counts neither, so "single lengths are removed two at a time"
does not follow. It needs a switch with balanced numbers and lengths, as in the leaf proof.

## Lemma 6 (the fan): stands

* By hand: block starts (h−1)², h(h−1), h² are right; the four lists fill 2h(h−1) to 2h(h+1)−1; degrees are 2 except
  the last row (1 each, middle 0). No cycle: a cycle's lowest-row (largest row index) node would have two edges
  upward. Each path has one node with no edge upward, the middle of an even row, so there are J paths.
* Program, J = 1 to 150: places, degrees, J paths, no cycle. All agree.

**The free ends, for whoever comes next** (program, J = 3, 5, 8; fits the construction): path h (h = 1..J) has
4(J−h)+5 nodes and its two ends on the low numbers J²+h−1 and J²+2J−h+1. So the ends are paired as nested
brackets about J²+J. These 2J numbers need one more edge each; J²+J is untouched and needs two (or one, if a path is
to end there). The next unused place is 2J(J+1), the next unused high number J(J+1).

**"One long stretch can take them all": not part of the lemma and not shown.** The node count (2J²+3J) fits, but the
later edges must join the J pieces in one order into one path, with no cycle; with the pairing above this is a
condition on the strip. §4.2 says it is not written; say "could" in §4.1.

**"As wide as the slack rule allows"** (§0, §4.1): a heuristic. Lemma 2 bounds the slack, not a width, and only for
a bounded number of leaves. Say "about as wide as the slack rule seems to allow for boundedly many leaves".
Also the caption's "each odd row" means rows of 1, 3, 5, ... numbers (rows 0, 2, 4 in the proof's count).

Not checked: the two figures and the tables in `path_finish.out`; the two web searches.
