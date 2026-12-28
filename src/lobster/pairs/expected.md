# Written before any run (28 Dec 2026)

Step 1, rules on requests (p,q) = places of the first and last spine node, both from the bottom of their sides:
1. Two bare leaves at a spine node (R1 with j = 0): holds from letters that already have a leaf there; failures
   mostly where the count mod 2 changes.
2. Two equal branches with j >= 1 leaves: fails when the node has none of that branch, holds (nearly) once it has two.
3. j even (2 nodes mod 4 are added) does worse than j odd (the parity of the sum target is kept) .
4. Two more leaves on a branch node: the worst of the three.
5. A shift of p or q by the growth of its side repairs most failures.

Added after the first runs, before the next:
6. alpha with two spine nodes: needs the numbers of non-bare branches k, l to differ by at most 2 plus something that
   bare leaves buy. 7. Graceful-only requests keep far more than alpha requests, and with a free shift nearly all.
