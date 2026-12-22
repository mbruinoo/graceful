# Expected before the runs, and what came out

Notation: a branch B with root b, f nodes on b's side, g on the other, n = f + g. A labelling with a gap under every edge = a choice of rows
(b's side, counted from outside) and columns (other side, from outside) so that row + column takes every value 0..n-2 once on the edges.
S(B) = rows b can take. Centred place x_u = row - (f-1)/2 or column - (g-1)/2.

## Run 1: which slots
Balance (one line): adding row + column over all edges gives sum over inner nodes of (deg u - 1) x_u = 0, leaves do not count. This contains Rosa's parity condition.
Guess 1: balance explains most of the missing slots (more than 70 % of the slot-missing branches at 12 nodes exactly), the missing middle in particular:
one heavy node on b's side wants the middle for itself. The 285 empty ones are mostly not explained by balance.
Guess 2: the joining rule with exact smaller sets gives the exact set for about 60 % of the branches with 2 or more branches at b, less than half of the slots in the middle.

Found (run 1, all branches to 16 nodes): guess 1 wrong. Balance explains 427 of the 5,213 missing slots at 12 nodes, and 6 of the 360 missing middles. Guess 2 wrong: the
joining rule at the root gives the exact set for 1,164 of 4,766 (24 %).
Not guessed: the share of full branches rises with n (64 % at 12, 86 % at 16), and depends on the largest degree above all.

## Run 2: degrees at most 3 (edge above the root counted), n = 13 to 18
Guess (after n = 16): balance becomes the exact rule except for the two end slots of bare tails; the other exceptions die out near n = 18.
Found: at n = 18, 44 of 127,912 branches differ from balance: 41 bare tails, 3 others. (n = 17: 41 tails, 10 others; n = 16: 41 tails, 34 others.)

## Run 3: marked sets
Guess: "a given leaf comes off alone" costs about a third of the slots, and the loss does not go away with n.
Found: wrong. Degrees at most 3: 83 % of the slots kept at n = 9, 98 % at n = 16.

## Run 4: larger branches by search
Guess: random branches with degrees at most 5 on 24 and 30 nodes have every slot that balance allows.
Found: 300 of 300 at n = 24.

## Run 5 (written before the run): two marks
Guess: the pair (slot of b, place of q) also fills up to what balance allows, about 3 to 4 nodes later than one mark. The corner pair, b on slot 0 and q beside the gap, stays the worst.
Found: pairs do fill (at most 3 edges, 3 or more steps apart: 45 % of the pairs balance allows at 9 nodes, 79 % at 14), but later than guessed; the whole pair set only in 2 % at 14.
The corner is indeed the worst: 11 % for neighbours at 14 nodes, 71 % at 3 or more steps.

## Run 6: at most 4 edges, 17 nodes
Guess (made from the 16-node counts, written down after the run): the number of exceptions other than tails stops growing at 17.
Found: wrong, 4,362 to 5,857; only the share falls (3.5 % to 1.8 %).

## Run 7: which branches have no slot, and what gives one back

Seen before writing this: all 98 trees on 7 to 13 nodes that have diameter 4 and are not caterpillars have no line with a gap (also the 58 on 14).
The node above C with one leaf rescues about two thirds of the no-slot branches, with a leaf and a leg of 2 about 94 % (12 nodes).

Guess before the run: a branch C without a slot stays without one under "node above + one leaf" always when the new tree still has diameter 4
(that is the argument), and seldom otherwise. For the builder's failing branches (rerun of src/two): most of 20 or more nodes do have a slot and the rules miss it.

Result: first half right, second half half right. All diameter-4 units stay without (25 of 25 at 12 nodes); of the others 67 of 260 stay without, about a quarter, more than "seldom".
Builder: 7 of the 10 recorded cases have slots (right). Not expected: filling thin sets too brings crowded trees to 60 of 60 at 100 nodes.
