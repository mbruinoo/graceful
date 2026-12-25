# Interim, three pieces (24 Dec 2026). Working notes, not a write-up.

Limit n -> infinity: word = curve, share of side R per node in [1/3, 2/3]; A' = "one end extreme, the other mu*m or more away";
X, Y by Statement N. room = least slack of a layout's inequalities, as a fraction of n. All numbers from sampling and climbing, no proof.

* mu = 8/25, two pieces: room goes negative (about -0.005). Fails in the limit.
* mu = 8/25, three pieces: positive on all instances tried; least best room about 0.001 to 0.002. Critical corner: share 1/3 on the first two
  thirds, 2/3 after, t = R/2, v at 0.01 to 0.04. Greedy covers needed 16 layouts and were still growing.
* mu = 0.26, three pieces: least best room 0.0125 on 75 instances; a fixed set of 10 layouts has room >= 0.0055 against the last climb.
* Slope of A': one-cut walk (all words) closes every demand from 74 nodes at 0.26 and from 97 at 0.24 (run to 107, 115). Below that, some demands
  are not closed by one cut. So 8/25 comes from the base sizes, not from the argument. q >= 4 suffices at 28, 29, 30 nodes (every word, 0 open).
