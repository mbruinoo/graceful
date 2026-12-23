# Reader B: guesses, written before any run

* `parity_b.cpp`: 0 violations of the count rule for every pair of trees, not only leaf moves. Odd moves repaired by leaves of S alone: some when p is a leaf of S, none when it is not.
* `branches_b.py`: every case in the hypothesis graceful. Controls (roots on the same label t but different numbers of low labels) mostly fail.
* `onecut_b.py`: the two lists of trees are equal at every size. Trees with a layout: 1, 3, 10, 30, 86, 238, 648, 1700 at 7 to 14 nodes (referee A's table: nested plus "only halfway").
* `lines_b.cpp`: 602,057 labellings to 14 nodes if I count as the note does; balance and end lemma never broken; dropping "k smaller than the side" breaks nothing at n of 2 or more, or makes the statement meaningless.
* `tree19_b.cpp`: 298, 0, 672, 1645, 672, 0, 298.
* `prop7_b.py`: 783 pairs with sides to 13, no disagreement there or beyond.

**After the runs:** all as guessed except two. The controls failed always, not mostly (0 of 788 graceful). I count 692 pairs, not 783: a different convention for sides of equal size (see the proof file, section 7).
