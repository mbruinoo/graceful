# Star slicing, second pass: an exact solver (30 Dec 2026)

**Found.** Rule S survived every attack: no NO on 32 awkward trees of 21 to 60 nodes, and no exception for any tree up to **16** nodes (was 15).
It cannot be sharpened to "any end will do": from 11 nodes the choice of end matters. But one rule for *which* end has no exception to 15 nodes:
**cut a star whose joint has the most neighbours.** All of this is **Observation** at the sizes given; nothing is proved.

![the 16-node tree, a labelling obeying Rule S, and its linear diagram](../../figures/stardebt_slice.png)

## Words

| handle | plain meaning | example |
|---|---|---|
| end star, cut | the next-to-last node of a longest path with its leaves; removing them | red nodes 8, 6, 7 in the picture |
| rest | what is left after a cut | everything not red |
| block | an unbroken run of whole numbers | lengths {3,4} and {6,...,15} are two blocks |
| Rule S | some graceful labelling and some order of cuts, down to a star, has each cut star's leaves on consecutive numbers and each rest's edge lengths in at most two blocks | the picture |
| order | which end is cut at each step (orders that differ only by symmetry are counted once) | red, blue, green, yellow |
| "length 1 stays" | Rule S, and every rest that has an edge still has the edge of length 1 | fails on the pictured tree |

## Method

One SAT instance per tree and order ([`slicesat.py`](slicesat.py)). NO means unsatisfiable for that order; NO for a tree means unsatisfiable for all orders.
Every YES is re-checked from the definitions; the saved large labellings are also checked by a separate short program ([`check_wit.py`](check_wit.py),
[`slice_wit.json`](slice_wit.json)).

## 1. Rule S

* Large trees, one random order each: spiders with legs of 2, 3, 4; combs with teeth of 2, 3, 4; stars of 2 or 3 leaves joined at a node (by an edge or a path); binary
  trees; random trees. YES on 32 trees, 21 to 60 nodes. 17 of them (21 to 40 nodes) were run without saving the labelling.
* Not decided (900 s, no answer either way): binary trees on 39 and 63 nodes. The binary trees on 31 and 47 nodes are YES.
* The three families the first pass's search missed (binary on 31, legs of 2 on 37, legs of 3 on 40) are all YES: those misses were the search's.
* All trees to 16 nodes: follows from the "length 1 stays" run below plus the one tree it misses, which obeys Rule S.

## 2. Sharper sentences

**Every order.** *Fails*, smallest at 11 nodes: edges 0-6, 0-9, 1-0, 1-2, 1-3, 1-4, 1-5, 6-7, 6-8, 9-10. Cutting the 4-leaf star and then the 2-leaf star is
impossible: none of the 5,088 graceful labellings (counted as labellings with node numbers 0..10) puts both stars' leaves on consecutive numbers. Confirmed by a
separate brute force. Trees with a failing order: 1 at 11 nodes, 3 at 12, 4 at 13.

**A rule for which end** (first tree with no success):

| rule | some tie must work | every tie must work |
|---|---|---|
| star with most leaves | 11 | 11 |
| star with fewest leaves | 14 | 12 |
| star whose joint has least degree | 14 | 11 |
| **star whose joint has most degree** | **none to 15** | 11 |

(Joint: the node of the rest where the star hangs; its degree is counted in the tree as it is before the cut.) "Some tie" means: when several stars
have equal claim, one of the choices works. So the winning rule narrows the choice and does not always fix it.

Most-degree joint, to 16 nodes: every tree succeeds. On large trees, one tie choice each: YES on 26 of 27 tried (21 to 51 nodes); 10 stars of 2 leaves on
paths (41 nodes) undecided after 600 s.

**A condition on the rest, with a free order:**

| condition added to Rule S | result |
|---|---|
| numbers left in at most two blocks | fails at 10 nodes |
| the longest length (n-1) stays | fails at 13 |
| **length 1 stays** | holds to 15; **fails on exactly one tree of 16** |
| length 1 or length n-1 stays | holds to 16; **Fails** at 29 nodes (§2b) |

The 16-node tree: centre joined to a star with 2 leaves directly, and to three more through a node each. All 4 orders are UNSAT with "length 1 stays";
a second program ([`slice_brute.cpp`](slice_brute.cpp)) listed its 2,029,056 graceful labellings and agrees (Rule S possible, "length 1 stays" not).

## 2b. The last sharper sentence breaks at 29 nodes (later on 30 Dec)

**Found.** "Rule S, and after every cut the edge of length 1 or of length n-1 is still there" **Fails** on a 29-node tree: a centre with two 3-leaf stars joined
to it directly and four joined through a node each. All 6 cutting orders are unsatisfiable ([`ends.py`](ends.py)); a second program with its own encoding and
solver ([`second_end.py`](second_end.py)) says the same. Plain Rule S **holds** on this tree (both programs). Deleting any one leaf (or a leaf with the node it
hung on) gives a tree that works; smaller trees of other shapes were not searched beyond the exhaustive runs to 16 nodes.
![the 29-node tree](../../figures/stardebt_end29.png)

Rebuild: `python3 second_end.py` and `python3 second_end.py S`; `python3 shrink.py`.

* Keeping the *same* one of the two lengths throughout: possible on every tree to 16 nodes. On 24 nodes (one star joined directly, four through a node, 4 leaves each)
  only length n-1 can be kept, length 1 cannot, in any order.
* Large-tree pass of [`ends.py`](ends.py) before the break was found: 22 trees of 19 to 39 nodes got a YES; it was stopped there. A "NO on these 3 orders" is not a NO: two of three such trees worked on another order.

All of section 2 is under **Rule S**, not S+.

## 2c. Two entries of the shared board, checked with this solver ([`board_check.py`](board_check.py))

* The two 16-node trees listed there: each builds with "numbers left in three blocks" alone and with "lengths touch an end" alone, not with both. **Confirmed** (`board_check.py two16`).
* "Lengths in two blocks, numbers left in three, waiting numbers in two": no failing tree to **16** nodes, exhaustive (`board_check.py num3,wait2 4 16`).

## 2d. Spiders with all legs of 3 edges, rule S+

S+ (S, and each cut star's leaves and joint all above or all below its centre): YES for 3 to **10** legs ([`spider3.py`](spider3.py)); 11 and 12 legs undecided (not finished in 900 s).

## 3. Not done

* What must be remembered between cuts (the brief's step 3): untouched.
* "The next block grows on a predictable side": not tested.
* The brief's stopping test is not met: Rule S is alive, and "most-degree joint" survives 16 nodes. How ties should be broken is open.

## Words for the next worker

The loose end worth a look: "length 1 stays" misses one tree in 19,320 at 16 nodes, and "1 or n-1 stays" misses none. It says one block of lengths
starts at 1, so the rest's lengths are {1..a} plus one other block: two numbers to remember about lengths instead of four.

Rebuild: `pip install python-sat networkx`, then the commands at the top of `slicesat.py` (`policy 16` for the rule on the end); `g++ -O3 -o slice_brute slice_brute.cpp && ./slice_brute n a b a b ...`
