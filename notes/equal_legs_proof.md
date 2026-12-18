# Equal-leg spiders grow one leg at a time, each new leg as one block in the middle

**Statement.** Let S(L^r) be the spider with r legs of L edges each. Start from the zigzag on one leg
(centre 0, then L, 1, L−1, 2, …). Then legs can be added one at a time, r = 2, 3, 4, …, so that

* every stage is a graceful labelling of S(L^r) with the centre at 0;
* the new leg takes L consecutive labels (one block), placed in the middle of the line;
* the old labels keep their order: those below the block stay, those above it move up by L.

**Status.** Hand argument below; one independent referee found no gap (18 Dec), and a script agrees for L, r ≤ 30. Not yet marked Proved: that word needs a second referee. That S(L^r) is graceful
with the centre at 0 is not new: the labelling F is Theorem 3.1 of K. Rhys, *Every spider with at most six legs is
graceful*, preprint 2026, [doi:10.5281/zenodo.22837484](https://doi.org/10.5281/zenodo.22837484) (not peer reviewed),
with the zigzag chosen as its path order. What is added here is the leg-by-leg reading (parts 2 and 3) and a
self-contained check of part 1.

![F(3,r) for r = 1..4; the shaded block is the leg just added](img/equal_legs_build.svg)

## The labelling

Let ρ = (ρ_1, …, ρ_L) = (L, 1, L−1, 2, …) be the zigzag order of 1..L. Two facts about it:

* (Z1) the steps |ρ_j − ρ_{j+1}|, j = 1..L−1, are L−1, L−2, …, 1: each of 1..L−1 once;
* (Z2) the odd places hold the top h = ⌈L/2⌉ values (L−h+1..L) and the even places hold the bottom L−h values
  (1..L−h).

Cut the labels 1..rL into r blocks of L: block k is L(k−1)+1 .. Lk. Number the legs 1..r. Define F(L,r): the centre
gets 0, and the vertex at distance j on leg i gets

* L(i−1) + ρ_j if j is odd (a label in block i),
* L(r−i) + ρ_j if j is even (a label in block r+1−i).

In words: leg i bounces between block i and its mirror block r+1−i. By (Z2), in block k the top h places belong to
leg k and the bottom L−h places to leg r+1−k.

## Part 1: F(L,r) is graceful

*Labels.* Block k receives ρ_j for all odd j (from leg k) and for all even j (from leg r+1−k), so each of its L
labels is used once.

*Brackets at the centre.* Leg i starts at L(i−1) + ρ_1 = Li. These r brackets have lengths L, 2L, …, rL: the
multiples of L.

*Other brackets.* On leg i, between distances j and j+1, the two labels differ by
(L(i−1) + ρ_j) − (L(r−i) + ρ_{j+1}) = L(2i−1−r) + (ρ_j − ρ_{j+1}) if j is odd, and by
(L(r−i) + ρ_j) − (L(i−1) + ρ_{j+1}) = −L(2i−1−r) + (ρ_j − ρ_{j+1}) if j is even. In both cases the length is

  | L·c_i + e_j |, where c_i = 2i−1−r and e_j = (−1)^(j+1) (ρ_j − ρ_{j+1}).

By (Z1), |e_j| runs over 1..L−1, each once; write d = |e_j|. The numbers c_i run over −(r−1), −(r−3), …, r−1, a set
symmetric about 0. Legs i and r+1−i have opposite c. So for a fixed j and a fixed c > 0 in the set, the two legs
with c_i = ±c give the two lengths Lc + d and Lc − d (in some order), and if r is odd the middle leg (c = 0) gives d.

Now list them. Lc + d has remainder d and quotient c on division by L. Lc − d = L(c−1) + (L−d) has remainder L−d
and quotient c−1. As j varies, d and L−d each run over all of 1..L−1. So every nonzero remainder occurs with
quotients c and c−1 for each positive c in the set, and with quotient 0 when r is odd:

* r even: c = 1, 3, …, r−1, quotients {1, 3, …, r−1} and {0, 2, …, r−2}: every quotient 0..r−1 once;
* r odd: c = 2, 4, …, r−1, quotients {2, 4, …, r−1} and {1, 3, …, r−2}, plus 0: every quotient 0..r−1 once.

So the non-centre brackets have exactly the lengths in 1..rL that are not multiples of L, each once. Together with
the centre brackets: every length 1..rL once. ∎

(Only (Z1), ρ_1 = L and ρ being an order of 1..L were used here; this part is Rhys's theorem.)

## Part 2: the centre leg is one block

Let c = ⌈r/2⌉, the centre leg.

* r odd: block c is its own mirror, so leg c lies entirely in block c and fills it: labels L(c−1)+1 .. Lc.
* r even (c = r/2): leg c has its odd places in the top h places of block c and its even places in the bottom L−h
  places of block c+1, by (Z2). These are next to each other: labels L(c−1) + (L−h) + 1 .. Lc + (L−h).

Either way leg c occupies L consecutive labels.

## Part 3: taking the centre leg out leaves F(L, r−1)

Here r is the number of legs before removal. Remove leg c and close the gap: labels above the block drop by L, the rest stay. Renumber the remaining legs
1..r−1 in order (leg i keeps its number if i < c and becomes i−1 if i > c). Claim: the result is F(L, r−1).

Take a remaining leg, old number i, new number i′.

*r odd*, removed block = block c exactly. A label in block k stays if k < c and drops by L if k > c.

* i < c (i′ = i): odd places are in block i < c and stay: L(i′−1) + ρ_j. Even places are in block r+1−i > c and
  drop: L(r−i) − L + ρ_j = L((r−1)−i′) + ρ_j.
* i > c (i′ = i−1): odd places are in block i > c and drop: L(i−1) − L + ρ_j = L(i′−1) + ρ_j. Even places are in
  block r+1−i < c and stay: L(r−i) + ρ_j = L((r−1)−i′) + ρ_j.

*r even*, removed block = top of block c and bottom of block c+1. Labels in blocks below c stay, labels in blocks
above c+1 drop by L; in block c only the bottom places remain (they stay), and in block c+1 only the top places
remain (they drop by L).

* i < c: as before (odd places in block i < c stay; even places in block r+1−i > c+1 drop).
* i > c+1: as before (odd places in block i > c+1 drop; even places in block r+1−i < c stay).
* i = c+1 (i′ = c): its odd places are the top of block c+1 and drop: L·c − L + ρ_j = L(i′−1) + ρ_j. Its even
  places are the bottom of block r+1−(c+1) = c and stay: L(r−c−1) + ρ_j = L((r−1)−i′) + ρ_j.

In every case the new label is the F(L, r−1) label of leg i′. ∎

## Reading it forwards

Run Part 3 backwards. From F(L, r−1), open a gap of L labels in the middle (after label L(c−1) if r is odd, after
label L(c−1) + ⌊L/2⌋ if r is even, c = ⌈r/2⌉), put the new leg there, and the result is F(L, r), graceful by Part 1.
F(L,1) is the zigzag. So the whole family is one chain

  zigzag = F(L,1) → F(L,2) → F(L,3) → …

with every insert a single block in the middle and the older legs pushed outward: the first leg ends up outermost,
exactly the habit seen in the searched chains (LOG (176)).

Inside the new block the leg is itself a zigzag when r is odd (top, bottom, top−1, …), and when r is even it is the
zigzag cut in half and swapped (it starts at the middle of the block, since the top half of the values sits in the
lower half of the block).

## What this does and does not say

* It gives a leg-by-leg build for equal legs of any length and any number, with a rule simple enough to draw.
* It does not give a rule for unequal legs. The one-block insert fails already at (2,2,3)
  ([spider write-up](spider_legs.md)); what replaces it there is the open question.
* The block positions agree with the one-block lemma of the helper report (old brackets not crossing the gap have
  lengths L, 2L, …): for r odd those are the centre brackets of legs 1..c−1.

## Checks

* `python3 src/attack2/explore/leaflast/equalarm_block.py 30 30`: for all L ≤ 30 and r ≤ 30 (870 removals), F(L,r)
  is graceful, the centre leg is L consecutive labels starting where Part 2 says, and closing the gap gives F(L, r−1).
* Picture: `python3 src/attack2/explore/leaflast/equalarm_fig.py` draws the figure above.
