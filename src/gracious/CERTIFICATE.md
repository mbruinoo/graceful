# Certificate format (`cert_k<k>.jsonl.gz`): one detachable piece per line, gzipped JSON

**Setting.** A tree is two-coloured: nodes are *down* (0) or *up* (1). A **k-gracious** labelling of a tree with m edges gives the nodes and edges remainders mod k such that node numbers occur as often as among
0..m mod k, edge lengths as often as among 1..m mod k, and every edge's length is (number of its up node) − (number of its down node) mod k. (Grannell, Griggs, Holroyd 2001.)

**A piece** is cut from a tree at 1, 2 or 3 distinct nodes (the *cut nodes*, which stay). At cut node i some of the branches are taken off, a branch being a neighbour together with everything behind it. The branches taken at
different cut nodes share no node, and no cut node lies inside a taken branch. The number of edges taken is a multiple pk of k.

**A line:** `{"k":6, "cuts":[[colour, forest, full], ...], "lab":{key: labels}, "repair":{key: [j, [labels for b = 0..k-1]]}}`
* `colour` of the cut node (0 down, 1 up). Only relative colours matter: swapping all colours gives an equally good piece.
* `forest` is the taken branches, each written `(` + its children + `)`: `()` is one edge to a leaf, `(()())` an edge to a node with two leaf children. Colours alternate down the branch.
* `full` = 1 means the taken branches are **all but one** of the node's neighbours (the one kept, x, is its "parent").
* `key` is the numbers on cut nodes 2 and 3, comma separated (empty string for a one-node piece); cut node 1 always has number 0.
* `labels`: the numbers of the new nodes, in preorder of the forest text, cut 1 first, then cut 2, cut 3.

**`lab[key]` is right** if the new node numbers use every remainder exactly p times, and so do the new edge lengths.

**`repair[key] = [j, L]`** is used when cut nodes' numbers `key` admit no such labelling. Cut j (0-based) has full = 1. Its node v had number r_j and the edge to x had some length b; x therefore had number r_j − b if v is
up, r_j + b if v is down. For **each** b = 0..k−1 the labelling `L[b]` is of the piece in which cut j is replaced by the cut node x (number 0, colour opposite to v's) with the single branch `(` + forest_j + `)`, listed
**first**, followed by the other cuts in their order; every other cut node's number is lowered by x's original number. The new nodes (v among them) use every remainder p times plus one extra copy of a, and the new
edges every remainder p times plus one extra copy of b, where a = b if v is up and −b mod k if v is down (a is v's old number seen from x).

**Why a line serves.** Remove the piece; by induction the rest has a k-gracious labelling; put the piece back with `lab` (or, with `repair`, also remove v and relabel it). So a smallest tree with no k-gracious labelling has no
listed piece. A piece with a repair line may be used only where each repaired cut j really is full, and its parent x lies in no other taken branch.

**Second half to check:** every tree with more than N edges contains a listed piece (with the conditions above).

*Note (reader B):* the *full* mark on a line without repairs has no effect on the put-back step.
