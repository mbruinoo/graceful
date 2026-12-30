# Paying back complete sets of remainders, k = 6 on: not closed

**Result.** The list of detachable pieces for k = 6 **did not close** in this unit; neither did the controls k = 4 and 5 (k = 2 and 3 closed). This is a limit of the program's size caps and speed, **not** a
counterexample. What did come out (Observation, one program): a piece hung at **one** node can fail when it has k edges, but none fails with 2k edges, as far as checked.

![a piece that fails, and a bigger one that works](../../figures/gracious_pieces.png)

## Words
| word | meaning | example |
|---|---|---|
| k-gracious | graceful with a two-colouring (every edge's length is top colour minus bottom colour), only remainders mod k counted (Grannell, Griggs, Holroyd 2001) | right-hand drawing, k = 4 |
| piece | branches cut off at one node; the node stays and keeps its number; the new nodes and edges must use each remainder equally often | left: two 2-edge branches |
| two-node piece | branches cut off at two nodes; must work for **every** pair of numbers on the two nodes | a leaf at one node, a 2-edge branch at another |

## One-node pieces (`python3 rooted.py k p`: every rooted tree with pk edges)
| k | edges | rooted trees | without labelling |
|---|---|---|---|
| 3 to 10 | k | 4 to 1842 | none for k = 3, 6; else 1 or 2, root with two children that carry only leaves (k = 4: the path of 5 nodes rooted at its middle) |
| 3, 4, 5, 6, 7 | 2k | 48 to 87811 | **none** |
| 4, 5 | 3k | 12486, 235381 | **none** |

## Closure (`python3 two.py k Q maxsize`; `closure.cpp` is the one-node-only version)
Grows rooted trees that contain no one- or two-node piece (at most Q edges per piece, so entries stay bounded) and stops when there are none left.
* k = 2 (Q = 4) and k = 3 (Q = 6) close: a control of the paper's theorems, not a new claim.
* k = 4, 5: trees with many equal branches at one node survive to 60 edges; those need one-node pieces of k copies, above the caps tried (Q ≤ 2k).
* k = 6: at Q = 8 and 12 the Python sets are too slow to get past about 10 edges.
* One-node pieces alone never close: branch sizes can dodge 0 mod k.

## Why two-node pieces fail
Three 2-edge branches at three nodes fail mod 6 for 24 patterns of node numbers and colours (`brute.py`). Longer pieces fix the case tried: along a spine carrying 2-edge branches, the end of 11 edges plus one leaf elsewhere
works for every pattern, while the end of 5 edges plus a leaf fails for exactly one.
Some failures are forced: if every new node has the same signed degree mod k, the node numbers on the cut nodes must satisfy a linear equation (e.g. leaf pieces only).

## Next
A compiled closure with one-node pieces up to about k² edges and two-node pieces up to 2k, testing goodness by backtracking instead of storing sets; then the paper's repair (relabel the neighbour of the cut), not tried here.
