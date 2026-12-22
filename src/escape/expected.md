# Written before looking (22 Dec 2026, 11:30)

* A path with v on slot 0 is a walk over the slots. A 3-step on it takes out three brackets, which leaves four
  pieces of path, and joins the pieces up again with the same three lengths. (The "3-opt" move of the travelling
  salesman.) So a line that is zigzag apart from a few **breaks** gets at most a few more or fewer breaks.
* I expect: the long leg is grown first as a zigzag (no 3-step at all), and the 3-steps come while the *short* leg
  grows. Their number should then go up with the short leg b (about one for every 3 to 6 nodes) and not with a.
  If instead the long leg is grown last, about one 3-step every 3 to 6 nodes of a.
* I expect that lines with a bounded number of breaks are enough, and that a rule can be read off them for each b.
  I do not expect one rule with a bounded number of breaks to serve all b, unless it is of Euclid type.
* Shape of the 3-steps: mostly a swap of two brackets near the end of a zigzag piece plus one repair far away.
* For bushy trees: breaks per node will not stay bounded; I expect the description to fail there.
