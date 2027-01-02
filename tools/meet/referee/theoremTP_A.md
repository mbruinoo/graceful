# Theorem TP: referee A

Read: [notes/zero_two_piles.md](../../../notes/zero_two_piles.md) §§3 to 7, as committed at 2c2f9926. 2 January 2027 UTC.

## Verdict

**No counterexample and no broken item. Theorem TP passes referee A, with the mends below.** This does not make it Proved: the
clean write-up by reader B is still owed.

* The list of §6 is complete and no position falls in two rows (own list of positions drawn up first).
* A program written from the text, with no random choice, carried the list out and tested every labelling from the edges.
  All 2,611 requests on rests of 3 to 8 nodes came out. All 3,000 seeded random trees came out, 16 of them only with larger piles.
* An exact search (16,195 instances) found no labelling only for the middle of D(a,b).
* No paper was opened, nothing was downloaded, no outside query was made. The writer's programs were not run.

## Item by item

| item | result |
|---|---|
| §3 dealing lemma (with T at most P), groups, arm | sound, by reading and by program |
| §3 "only constants can meet constants" | **mend** (1) |
| §3 / rows B, "T first, then c" | **mend** (2) |
| §4 signs, table of case 1 (A with j = 3 included) | sound; each sign worked again by hand |
| §4 case 2, which piece decides | sound; **mend** (3) in wording |
| §5 Lemma S: speeds, half of the tuner, order, deep child of the pile on 1, exact values, swap in (b), tuner's parent in (a) | sound |
| §6 the list | sound; **mends** (4) to (6) in wording |
| row B4 | **mend** (7): the page gives no proof; one is below |
| row C3, P even and P odd | sound |
| rows D1 to D3, E1 to E4, parities of F1 to F4 and E4 | sound |
| row F5 | sound; state the order of "last" and "after" (from v toward q) |
| row F6, k = 1, 2 | sound; **mend** (8) |
| row F6, k = 0 | sound, and its last branch never occurs: **mend** (9) |

### Mends

1. A left-over fraction is also taken of a free number (a third or fifth of x), not only of T+i, c and constants. So "free numbers
   avoid what is used" must read: x is chosen so that x **and the fractions taken of it** avoid what is used. There is room. Also,
   for one left-over 2 at a number g that is itself one of a pair 1, 1, the option (-g, -2g) repeats the length g: take thirds.
2. Say c < T, so that P+c is at most M.
3. "Room": both sides of rows four and five need it, not only x < g/2. It holds, since the deciding node's class is a free number or
   a fraction of T+i, never a low constant. In (2, 2, 2) "the rest depends on r only" holds with y held fixed.
4. "A node of W off the way" and "every node off the way": say that the piles are not counted (A1 says so, the others not).
5. A2: with an even number of branches at z a single 1 is left at z and e together, of class T. With one pile in W and P even, T is
   odd, so a child of z must be pushed. The rule for the ends covers it; say so in the row. It occurred (24 requests at 5 nodes).
6. C3, P even: the pushed child of s may itself have something left over; it then takes thirds or fifths.
7. B4. Let B be all that hangs at p on the side away from z, with p's leaves. Label B gracefully with p on 0 (children in pairs
   x, g-x, halves, high powers of 2; p's leaves take the rest). In coordinates put p = 1 and a node of B with label d at d+1. With K
   nodes of B other than p (leaves of p included), put z = K+2 and q's leaves on K+3, ..., N, with q = 0. The lengths are 1..K inside
   B, then K+1 for pz, then K+2 for zq, and K+3..N at q.
8. F6, k = 2: "all nodes of the way are in W" is false for z (degree 3). With U low nodes the sum is still odd, as stated.
9. F6, k = 0, no deep pile: "otherwise the sum with nothing pushed is even ..." cannot happen, so the branch can be replaced by one line.
   *Proof.* Cut every branch off the way down to its child and push all those children. Each cut removes an even number of nodes, so
   the sum over W keeps its parity. The result is a graceful labelling of a caterpillar with the same W (k = 0), and in every graceful
   labelling the numbers on the nodes of even degree have an even sum. Each push changed the sum by its c_x, so the sum with nothing
   pushed has the parity of the total of c_x over all the children pushed. If the only node with a child and c odd is the parent of y, and y is
   its only child, that total is odd, and pushing y alone gives an even sum. So "push y" or "push y and another" always works.
   No tree for that last sub-case exists: also 0 found in 21,060 way shapes (`f6.py`).

### What the "else" rows contain

* **A2:** every node off the way (piles apart) has an even number of children, and by induction each is a 1.
* **D3:** N even, or N odd with a deep pile outside W.
* **E4:** exactly one w of W off the way, and it is the only deep child of any low node. Checked: a node of W off the way has a child,
  so if no low node had a deep child E4 could not arise, and two deep children would leave W empty off the way.
* **F6:** one pile in W: no low node has a child. Two: also, the last top node with a child has an odd number of low nodes after it.
  None: each low node with children has one, i is even, and some pile or child of a low node is deep.

## What was run

All in [theoremTP_check/](theoremTP_check/), `sh run.sh`; about 45 minutes, one thread.

| check | count | result |
|---|---|---|
| the list, every rest of 3 to 8 nodes, every p, q, v, four pile sizes (3,000 to 9,003) | 2,611 | 0 failed (D(a,b) skipped) |
| the same, random trees: z bare and v further out; F6 with no pile in W; long ways; P odd; §4 case 2 | 3,000 | all labelled; 16 needed piles 8 to 200 times larger (all in steps rows) |
| §4 case 2, which piece decided | group 27, row four or five 62, thirds or halves 30 | passed |
| C3 with one bare arm node (constant 1, A with j = 3 among them); pushed child with a left-over | 306 | 0 failed |
| F5 shapes with branches at the piles | 8,100 | 6,549 labelled; 1,550 not retried (piles too small for Lemma S's halvings); 1 failed at these sizes and came out with piles of 100,000 (run by hand) |
| exact search: rests of 3 nodes (leaves per pile 3 to 10), 4 (3 to 10), 5 (3 to 8), 6 (3 to 7), 7 (3 to 6) | 16,195 | 28 without labelling, all the middle of D(a,b) |

**Machine only.** These runs are evidence about the list, not part of its argument. Not checked: the counts of §8 of the page, the
constant in H(n) = (Cn)^n, §9. Every failure of my program in the rows with steps went away with larger piles.

## Lead: row A1 can mostly be a class row (not refereed)

A1 uses Lemma S, so it needs piles of exponential size. Run row A2's construction (e gets z-P, length P) on A1's trees instead,
with the branches grouped by §3 whatever they are.

* **Observation** (rests of 4 to 8 nodes, every A1 position): 523 of 524 labelled, with piles of a few thousand and no halving.
  Of 1,500 random A1 trees with up to 24 nodes, 1,499.
* **Why, for v = z** (a sketch, one author): z is then a top node and q the only low node, so no low node is awkward and P can be
  taken even with no parity condition. e uses the number T and the edge zp the length T, so e's children and z's other children are
  one class T, and §3 applies to any left-overs: 2s get thirds or fifths, which ask for no parity. The one thing left is a single 1
  with T odd (P even fixes T = M+1-P by the parity of M). It is cured by pushing another child of z. What remains is: z has exactly
  one branch e off the way, e's children leave a single 1, and M is even.
* The one miss among the exact positions is of that kind: rest with edges 01, 05, 12, 23, 24, 56, 67, piles at 3 and 4, v = 2.

Worth one unit: that remainder, and v beyond z, where awkward low nodes go through §4.
