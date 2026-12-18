# Leg-insert rules for spiders (centre at 0)

## What was found

1. **Lemma 1 (one-block inserts, exact criterion).** A leg of L vertices can be inserted at the centre with all L
   new labels in one old gap j **iff**
   * the old edges that do *not* cross gap j have lengths exactly {L, 2L, ..., qL} for some q >= 0,
   * (q+1)L lies in [j+1, j+L], and
   * the path P_L has a graceful labelling with an end at relative label (q+1)L - j - 1.

   The new leg is then: centre -> (q+1)L, followed by that path in the block [j+1, j+L].
   Status: hand argument, unrefereed (below). Brute force agrees in all 13 587 cases checked: 300 random graceful spider
   labellings with at most 4 legs of length at most 4, every gap j, and L <= 7 (`lemma1.py`). The third condition is
   not a restriction for L <= 12: every label is an end label of some graceful P_L (Observation, L <= 12, `pathends.py`).
   The user's interlaced block rule is the case q = 0.

2. **The one-block family is much bigger than the super-increasing one** (Observation; exact search using Lemma 1
   with every graceful block path):
   * 3 legs, n <= 16: 83 of 102 spiders can be built from the zigzag by one-block inserts alone. The 19 failures
     all start (2,2,·), (2,5,·), (3,5,·) or (4,4,·). Smallest failure: **(2,2,3)**.
   * 4 legs, n <= 16: 76 of 121. Smallest failure: **(1,2,2,3)**.
   On these ranges, whether a 3-leg spider can be built depends only on its first two legs: when a pair (c,L) can be
   continued, every third leg works.

3. **Explicit rule ZB (zigzag block chain).** This is the best fully explicit, drawable rule. Start with the zigzag on
   l1, which is interlaced at gap g = floor(l1/2). For each next leg L, insert one block [g+1, g+L] at gap g. Label it
   with the zigzag 0, L-1, 1, L-2, ... (complemented when L is odd), read from its middle end, so that the leg starts
   at absolute label L. Then set g <- g + floor(L/2). This works when, for every k >= 2,

   ceil(l_k / 2) = 1 + floor(l_1/2) + sum_{1<i<k} floor(l_i/2)

   i.e. the legs roughly double. Status: hand argument, unrefereed (Lemma 1 with q = 0, and the zigzag's middle
   end is on the high side, so the next state is interlaced again). It was run and the output checked for
   gracefulness on legs (2,3,5,9,17,33,65) n=135, (2,4,8,16,32,64) n=127, (1,2,3,6,12,24,48,96) n=193,
   (4,5,10,20,40,80) n=160 and (2,3,6,11,22,43) n=88 (`chainzz.py`).

   The equality loosens to "<=" (super-increasing legs) if P_L has an α-labelling with low side floor(L/2) and an
   end at any chosen high label. That holds for L <= 14 except one label when L ≡ 1 (mod 4): r = 3(L-1)/4 is missing
   for L = 5, 9, 13 (Observation, `alphaends.py`). I did not find an explicit construction, and a backtracking
   search stalls already at L ≈ 14–30.

4. **The real limit: block rules cannot be the general mechanism.** Lemma 1 shows why. A single block shifts every
   crossing length by exactly L and supplies exactly the lengths 1..L-1. So all edges that do not cross the gap
   must already sit on the arithmetic progression of multiples of L. The solver's inserts for long legs (L >= m)
   spread the new labels over almost every gap (`look.py`, e.g. L=25 into m=15 uses 18 separate runs).
   Experiments with restricted solvers agree:
   * at most 2 blocks per insert (any walk), greedy with 3 seeds: 2 of 12 random 4- and 6-leg spiders at n=40
     succeed. Failure examples: (7,8,9,15) fails at leg 15, (2,3,4,5,7,18) at leg 7 (`e3_B2_40.out`).
   * at most 2 new labels per old gap ("sprinkled" inserts): 10 of 12 succeed. The 2 failures are forced by counting,
     since L > 2(m+1): (2,4,5,28) and (1,10,11,17) (`e4.out`). With at most 1 per gap, every case fails at once by
     counting. So "spread thin" is not a restriction at n=40, but it is not a rule either.

## Candidate rules that failed (smallest counterexample)

| Rule | Status | Smallest counterexample |
|---|---|---|
| Z2: two blocks A < B (adjacent allowed), leg alternates A/B monotonically in each, 8 variants, with backtracking | Fails | path (2,5); 3 legs (2,2,3). 2 legs n<=30: 60/210 succeed (`z2_2_30.out`) |
| CZ: cut the zigzag 0,m,1,m-1,... into pieces and hang each piece from 0 by an end (attach labels = cut lengths) | Fails | (1,3); 3 legs (1,1,2). 3 legs n<=22: 32/274 succeed (`cutzig_3_22.out`) |
| One block per insert (Lemma 1, any block path) | Fails | (2,2,3); (1,2,2,3) |
| At most 2 blocks per insert, greedy | Fails (greedy) | (7,8,9,15) at n=40 (with greedy history; not proved impossible) |
| Explicit spiral r, r+1, r-1, r+2, ... for a path with end label r | Fails | P_3, r=0 (`pathend_try.py`) |
| Pure zigzag-in-one-block chain (rule ZB) | Proved only on the equality family above | any sequence off the equality, e.g. (2,3,7) |

## Proof of Lemma 1 (hand argument, unrefereed)

Put the block of new labels at gap j. An old label v becomes v + L if v > j, and is unchanged otherwise. An old edge
crossing gap j gets length ℓ + L. An edge not crossing it keeps ℓ. Call these length sets X + L and Y, where
X ∪ Y = {1..m}. The new leg has L - 1 internal edges inside a block of L consecutive labels. Their lengths are
distinct and less than L, so they are exactly {1..L-1}, and the path in the block is a graceful P_L. The centre edge
has length y0 in [j+1, j+L]. Gracefulness of the whole means Y ∪ (X+L) ∪ {y0} = {L..m+L}. Subtract L and use
X = {1..m} \ Y. This gives (Y - L) ∪ {y0 - L} = Y ∪ {0}.

* If Y = ∅, then y0 = L.
* Otherwise min Y - L lies in Y ∪ {0} and is below min Y, so min Y = L. Induction up the set gives Y ∪ {0} = {0, L, ..., qL}.
  The one element of Y ∪ {0} not of the form y - L is the top one, so y0 - L = qL.

The converse is the same computation read backwards. ∎

## Files and commands (all in this folder)

| Command | Output |
|---|---|
| `python3 lemma1.py` | `cases agree 13587 (of which insertable 1156) disagree 0` |
| `python3 pathends.py 12` | no missing end labels, n <= 12 (`pathends.out`) |
| `python3 alphaends.py 14` | missing high ends only L=5:3, 9:6, 13:9 (`alphaends.out`) |
| `python3 oneblock.py 3 16` / `4 16` | 83/102, 76/121 (`oneblock_3_16.out`; the 4-leg line was printed, file not kept) |
| `python3 chainzz.py 2,4,8,16,32,64 ...` | `ok` for all five sequences (`chainzz.out`) |
| `python3 e2.py all 2 30` | Z2: 150 of 210 fail (`z2_2_30.out`) |
| `python3 cutzig.py 3 22` | CZ: 242 of 274 fail (`cutzig_3_22.out`) |
| `python3 e3.py 2 K 40 6 10` (K=4,6) | ≤2 blocks: 2/12 (`e3_B2_40.out`) |
| `python3 e4.py CAP K 40 6 10` | CAP=2: 10/12, CAP=1: 0/6 (`e4.out`) |
| `python3 look.py SEED legs...` | prints new-label pattern `.##..#` per insert |

`ins.py` is the CP-SAT insert in a gap-count model. The variable n_j counts the new labels placed in old gap j, which
makes every old length linear in the n_j. Block, cap and shape restrictions are single constraints in this model.
`oneblock.py 3 20` did not finish in 250 s; it was not used.

## Suggested next steps

* Lemma 1 generalises to any number of blocks: an old edge gets the sum of the sizes of the blocks it crosses. Write
  the analogous exact criterion for "two blocks + an A/B ladder walk". The 2-block greedy failures suggest the
  criterion is rigid too, so the invariant probably has to be about the *length profile* (which lengths cross which
  gap), not a single gap.
* An explicit α-labelling of P_L with a chosen high end would turn the "<=" version of rule ZB into a hand-checkable
  theorem.
