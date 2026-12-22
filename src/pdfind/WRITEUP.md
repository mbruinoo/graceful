# A finder for PD, and an exact procedure that can say NO

**What was found (interim).** Every case of PD that was on record as undecided has a line: the five trees of `glue_A.md`, all 814 of `glue_B.md` (806 different ones), S(5,9,11,24), and the open form G cases of `src/bigpar` (all 429 two-leg trees with two spares on 26, 27, 28 nodes, all killers with two spares to 40 nodes).
Every line passes `check.py`, which shares no code with the search. No counterexample to PD.
The exact procedure `exact.py` (SAT) reproduces the counts on record to 13 nodes: P fails for 1, 1, 5, 6, 14, 16, 34, 44 rooted trees at 6 to 13 nodes, never at a node of largest degree.

The attack at 30 to 100 nodes is running.
