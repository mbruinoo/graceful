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
