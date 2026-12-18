# The smallest deep vertex with three neighbours, by hand

**Found.** For the three-leg spider on 7 vertices (legs of two edges each) with 0 on the centre, there are exactly
four graceful labellings, and exactly one of them lets a leaf be added last. That one is built from the star by three
one-leaf insertions with 0 never moving. Status: **Proved** for this single tree by the case check below
(reproduced by `src/attack2/explore/zero/hand7.py`); the general sentence "deep, three or more neighbours => one leaf
can be added last" is an **Observation** (n <= 11, `zero/lastmove2.out`).

![build](figs/hand7_build.png)

## The four labellings (centre = 0, labels 0..6)

Write a leg as centre - inner - outer.

1. Length 6 can only be the bracket (0,6), so 6 is an inner vertex.
2. Length 5 is (0,5) or (1,6).
   * (0,5): inner vertices 5, 6 and a third one x; lengths 5, 6, x are used at the centre.
     The outer brackets must give the other three of {1,2,3,4}, with x among 1..4. Checking x = 1,2,3,4 leaves
     x = 1: legs 0-1-4, 0-5-3, 0-6-2 (A) and x = 3: legs 0-3-1, 0-5-4, 0-6-2 (C) and 0-3-2, 0-5-1, 0-6-4 (D).
   * (1,6): leg 0-6-1; the remaining labellings give legs 0-2-5, 0-4-3, 0-6-1 (B).
3. So: A, B, C, D and no others (machine check agrees).

## Which leaf can come last (rule: Lemma IC)

A leaf at label p with bracket length k can be the last one added exactly when the brackets longer than k all
cross p and the shorter ones do not.

* A, leaf 3 on 5 (length 2): lengths 3,4,5,6 are (1,4),(2,6),(0,5),(0,6), all cross 3; length 1 is (0,1), does not. Works.
* B, C, D: every leaf fails this test (three checks each).

Removing leaf 3 from A and closing the gap gives legs 0-1-3, 0-4, 0-5-2: the spider with one short leg, 0 still on
the centre. Two more removals of the same kind end at the star 0-1, 0-2, 0-3. Read backwards, that is the picture.

## What the picture suggests for all sizes

* 0 sits at the left end, so every insertion is to its right and 0 never moves.
* Each new point lands exactly where the long brackets overlap. With three or more brackets leaving 0, the long
  brackets all start at 0, so they overlap on a whole stretch of the line and there is room to choose.
  A bridge has only two brackets at 0; that is where the room runs out. This is a heuristic, not an argument.
* Only one labelling in four works: the hypothesis must be about *some* labelling, never *every* labelling.
