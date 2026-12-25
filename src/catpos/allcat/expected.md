# Expected results, written before each run

1. (25 Dec 2026, before `every.cpp`) All caterpillars with at most 3 edges per node, any bare runs, 16 to 34 nodes,
   every node, every place. Expected: only two kinds of miss. (i) the parity exception: the only node with two
   neighbours takes the even places only; (ii) paths with 4k+1 nodes, an end on the middle place 2k/2 = k (there the
   two ends have place sum 2k and are different nodes on one side, so none can be on k). Nothing else from 16 nodes on.
2. (before `ends.cpp`) Pairs (first, last) with 0 0 0 allowed: in a path the two ends have a fixed place sum, so
   Statement A' fails for every path and for words with few 1s; expected rule: a pair is met exactly when the exact
   sum allows it, apart from corners; the exact sum should stop biting at about 4 to 6 leafed nodes.
3. (before `certmu.py`, part b) Size certificate of inner_25dec.md at small t with n >= 15.4 t: expected to close down to
   t about 300 at slope 0.26 (n about 4,600) and 200 at slope 0.22, because the windows (up to 29 nodes) are then a tenth of t.

## What came out
1: as expected (16 to 31 nodes). 2: expected right about the exact sum, wrong about where it stops (one leaf is enough); the forced zigzag of a bare beginning was not foreseen.
3: too optimistic: the certificate wants t of about 330 at slope 0.22 and 450 at 0.24, and even with the slope gone it stays open at t of 120 to 400.
