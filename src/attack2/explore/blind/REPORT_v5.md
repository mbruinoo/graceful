# Fresh eyes 5 (build history as a word), key points (7 Dec; plain-source version, the black box was refused)

* Legal words of length 1..8: 4, 20, 132, 992, 8780, 85116, 923140, 10792440; distinct placements built: 2, 4, 10, 26, 76, 224, 694, 2148 (6826 at length 9).
* Legality of a letter: the brackets over the gap must be exactly the longest ones (our leaf rule, found independently again).
* Every word is the reverse of a pruning order. Swap rule (tested exactly, 29,284 cases): (p,s)(q,t) = (q,t)(p+1,s) if q <= p; = (q-1,t)(p,s) if q > p; valid exactly when the vertex added first is still a removable leaf at the end. With the base rule these connect all words of a placement (tested to 6 edges).
* DIAMOND: if two leaves are both removable, each stays removable after the other is removed (2,368 pairs, no failure); removing any removable leaf from a buildable placement leaves a buildable one. Suggests an antimatroid on leaves and a greedy normal form (prune the highest removable leaf).
* No dead ends: (0,+) and (n,-) are always legal. Placements no word builds: 2 of 12, 14 of 40, 88 of 164, 528 of 752, 3326 of 4020, 21428 of 23576 at 4..9 edges; yet every tree SHAPE is reached up to 10 edges.
* A placement has at most m! words (the star).
