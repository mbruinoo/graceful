# Independent check of the k-gracious certificates

Written from `../CERTIFICATE.md` and the `cert_k*.jsonl.gz` files only.

## What the results are (rerun on the rewritten certificates, 30 Dec 04:28 UTC)
* **(A) every labelling is right:** k = 4 (98 lines), 5 (247 lines), 6 (2301 lines): no bad line.
* **(B) no large tree avoids the list:** k = 4, 5, 6 all pass. (B) is `centroid.py K` and `small.py K M` with M at least the largest size `centroid.py` reports (10 edges for k = 6, 12 for k = 7), together: the first tests only one tree of each size for pieces pointing towards the centroid. For k = 6 every tree with at least 6 edges contains a listed piece; the few smaller trees have checked gracious labellings.
* **History.** On the first certificates k = 5 failed (spiders with 5 or more legs of 2 edges): a needed line had been written as two cuts at one node, which this checker rightly refuses. The program that writes
  the certificate was changed, and the files rewritten. `augment_k5.py` and `family.py` belong to that episode.

## How to run
    python3 check_a.py K ../cert_kK.jsonl.gz       # (A), seconds
    OUT=/some/dir python3 centroid.py K            # (B), K=4 seconds, K=6 about 2 min, K=5 about 2 min
    python3 small.py K MAXEDGES                    # (B), all small trees, direct search + labellings (MAXEDGES 12-13)
    python3 family.py                              # the k=5 spiders, direct search in any direction
    python3 random_test.py                         # 600 random trees per k
    OUT=/some/dir python3 augment_k5.py            # build the k=5 list with the missing line
    CERT=file OUT=/some/dir python3 centroid.py 5  # (B) on another list
    OUT=/some/dir python3 mutate.py K              # controls: untouched list passes, each planted fault is caught

`check_a.py` exits 1 on a bad line; `centroid.py` and `small.py` exit 2 when (B) fails.
`mutate.py` exits 1 if any control does not come out as expected. Its faults: one number in a labelling changed; all
one-node lines removed; all lines taking K edges removed; and, for K = 2 and 3, one line removed to make the all-sizes
half (`centroid.py`) fail. For K = 4 to 7 the all-sizes half has no planted-fault control.

## Method of (B)
`check_b.py` grows all rooted trees with no listed piece whose taken branches point away from the root.
Rooting anywhere is not enough (those sizes are unbounded), so `centroid.cpp` roots at the centroid:
an exact table of achievable sizes up to 345 edges, then for all larger sizes a table in which branches of 100 or
more nodes are only counted; no root without a piece has two such branches, or one and 99 other nodes, or 200 nodes
in small branches.

## Not checked
* The mathematics beyond the put-back step (a repair line was re-derived by hand: remove the pieces, label the rest
  by induction, drop v's number and the length of vx, relabel; it is valid, also when x is itself a cut node).
* `centroid.py` does not count the surviving trees; it decides which sizes have one.
* The random test is weak: it passed for the first k=5 list although that list had a counterexample family.
