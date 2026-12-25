# Expected, written before each run (lobster scan, 25 Dec 2026)

Words over 0, 1, 2, 3 = spine node bare / with a leaf / with a leg of 2 nodes / with a Y (a node with two leaves).

* **S0, known beforehand.** Subdividing every edge of a caterpillar with all degrees 1 or 3 and m = 2k + 2 nodes gives the word
  00 2 0 2 0 ... 2 00 (k twos), n = 4k + 3. One side is all two-neighbour nodes, so parity excludes every labelling when k is odd:
  n = 7, 15, 23, 31, 39, ... An infinite family with no alpha-labelling; the known no-alpha data to 36 nodes (Brinkmann et al.) agree.
* **S1.** Lobsters with no alpha-labelling at n <= 26: only the known sizes 7, 8, 9, 10, 10, 12 plus S0 (15, 23). Expect no Y word past 12.
* **S2, far end (analogue of N).** From some n around 14 to 18 the last spine node takes every place of its side, except where parity
  binds: S0-like words, words with one two-node, paths. Expect words with a leg to be better than caterpillars, since the middle of a leg is a
  two-node with unknown place (free).
* **S3, both ends (analogue of A').** p = 0 or 1, q >= 4 works from about 17 nodes for words without 000. Expect the leg to cost a little:
  q >= 5 and from about 20.
* **S4, growth.** The number of places a spine end takes grows with n (full side), not bounded.
