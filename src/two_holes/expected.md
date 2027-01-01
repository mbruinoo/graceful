# Expected, written before any run (1 Jan 2027)

* E1. Two holes, trees P, v with 3 or more neighbours: at p = 11, t1 = t2 = 1 fails under 0.1%; (2,2) solves about 85%;
  (3,3) about 50%. Harder than one hole of size t1+t2, because the two strides must give disjoint lengths (never both k = 1).
* E2. At fixed (t1, t2) the share of failures falls steadily from p = 8 to p = 11. Failures sit on star-like P.
* E3. Random trees of 20 to 40 nodes: nearly every two-hole request with t up to 3 is solvable.
* E4. The bottom: requests with two holes that no cut reduces are the ones with both hole nodes in large limbs; their
  count grows with p like the number of trees (share falling but not to zero).
* E5. One hole: failures are explained by "some node holds more than half of the leaves" only in part.
