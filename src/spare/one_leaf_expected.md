# Guess, written before the runs of oneleaf.cpp (1 Jan 2027 UTC)

* No rooted tree to 19 nodes fails the statement (T, or T with one leaf at v, graceful with v on 0).
* The (T, v) that need the leaf are exactly Van Bussel's class D' (two stars at the middle node w, a path of L >= 0
  edges at w, v its far end, the two star sizes failing the divisor rule), because src/exhaust already saw this for
  every node to 24 nodes. So every caterpillar case that needs the leaf has diameter 4.
* D' plus the leaf is found at every size tried.
