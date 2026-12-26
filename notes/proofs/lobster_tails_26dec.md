# Long tails with a leg on every second spine node: the two spine ends (reader B)

**Theorem.** *Take a lobster whose spine, read from one end, has at most 3 steps of any kind, then at least 4 steps "bare, with a leg of 2 nodes, bare, with a leg, …" (starting with either), then again at most 3 steps of any kind; a step is a spine node that is bare, or has one leaf, or has one leg of 2 nodes; no three bare spine nodes follow each other. Let it have n ≥ 19 nodes. Ask for the first spine node on place p and the last one on place q, where*
* *one of p, q is at most 2, or one of them is at most 2 from the top of its side, and*
* *p, q are not both below 4, and not both within 4 of the top.*

*Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) does it, unless the count mod 2 with forcing (§2) excludes the pair; an excluded pair is impossible.*

**Corollary (new here, §7).** *For n ≥ 47 the first condition may be replaced by: p and q differ by at least 14.*

**Why it matters.** This is a statement for all sizes with both ends chosen, for trees that are not caterpillars. One labelling with a repeatable block of 8 arcs settles infinitely many sizes.

**Verdict: proof complete, my check passes** (theorem). Computer-assisted: the small sizes, the cuts at 47 to 54 nodes and the labellings with a block at 73 to 80 nodes are computed, each by two separate programs and read a third time by mine (§8). By hand: the count mod 2, the step from n to n + 8, pasting and repeating (§§2 to 5). The status word is for the helm to enter. The Corollary has one program and one reader (§10).

![the same block of 8 arcs used once, then twice](../../figures/lobster_tail_repeat.png)

![which pairs of places are settled, for one tail of 51 nodes](../../figures/lobster_tail_pairs.png)

**Helm note, 26 Dec 2026.** A second referee attacked the material new in this file (Pasting Lemma, Lemma 1, sides differ by at most 3, the skeleton): all stand ([`lobster_tails_onB.md`](../../tools/meet/referee/lobster_tails_onB.md)). Its one repair is made below: in the Pasting Lemma and its proof "finished steps" now reads "steps before i or after j" (a finished step can lie between i and j). K may depend on the labelling; K = 4 works for all 311,093 stored labellings. Its §3 gives a proof by hand that the sides differ by at most 3. The theorem is entered as **Proved** in README §43; the Corollary (§7) is not.

First writer: [`TAILS.md`](../../src/lobster/TAILS.md). Referee A: [`lobster_tails_A.md`](../../tools/meet/referee/lobster_tails_A.md), stands with repairs. Where each repair is made: §9. The joining rule is **Classical** (Kotzig 1973, Lemma 5); the count mod 2 is Theorem 1.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012 (**Classical**), here with forcing. No statement of this kind for lobsters was found in our searches of 25 and 26 December; I made no new one.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, step | the spine read from one end: 0 = bare spine node (1 node), 1 = with a leaf (2 nodes), 2 = with a leg of 2 nodes (3 nodes) | 0 2 0: 5 nodes, a path of 3 with a leg of 2 nodes at its middle |
| tail word | a + body + e: a and e have at most 3 steps, the body alternates 2 and 0 and has at least 4 steps, 0 0 0 does not occur | 1 1 · 2 0 2 0 2 · 0 1 |
| side, place, depth | the two colour classes; a place is a position 0, 1, 2, … on the own side; depth = (size of the side) − 1 − place. "Extreme": place 0 or depth 0 | on a side of 5 nodes, place 1 has depth 3 |
| α-labelling | the places fill both sides, and the n − 1 edge sums (place + place) are 0, …, n − 2, once each. Graceful numbers: the place on one side, n − 1 − place on the other; a sum s is then an edge of length n − 1 − s | path a – b – c: a, c on 0, 1 and b on 0; sums 0, 1 |
| pair (p, q); met | the first spine node on p, the last on q; some α-labelling does it | |
| P, G | number of nodes on the side of the first, of the last spine node (they can be the same side) | |
| X, Y | X = the side of the body's spine nodes with a leg, Y = the other | |
| two-node, odd node | node with exactly 2 neighbours; with 1 or 3 | the middle of a leg is a two-node |
| w⁺ | the word w with 4 more steps in its body (8 more nodes, 4 on each side) | 2 0 2 0 → 2 0 2 0 2 0 2 0 |
| normal | a pair with p ≤ 2 and q ≥ 4 | (0, 7) |
| excluded | see §2 | |

## 1. Three simple facts

**Turning.** Replacing every place by its depth ("inside out") changes a sum s to n − 2 − s, so it gives an α-labelling again; and a word may be read from the other end. So we may take one of p, q at most 2 from the *bottom*, and call that one p. The other is then at least 4. **It is enough to treat normal pairs.** (That "excluded" survives turning is shown at the end of §2.)

**Lengthening.** *Inside a stretch that alternates 2 and 0 it does not matter where 4 more steps are put in: the new word is the same.* The longest alternating stretch of a tail word is its body, perhaps with a few steps of a and e; any other has at most 3 steps. So w⁺ is well defined, and every tail word with at least 35 nodes is w⁺ of a tail word with 8 nodes fewer: its two ends have at most 9 nodes each, so its body has at least 17 nodes, hence at least 8 steps. A tail word with n ≥ 19 nodes has at least 7 steps, so the 4 new steps can be put in after the third step and before the last three. The 4 new steps have 2 spine nodes with 3 neighbours and 2 leaves on X, and 2 bare spine nodes and 2 leg middles, all two-nodes, on Y.

**Sizes.** *The two sides of a tail word with n ≥ 19 nodes differ by at most 3.* (Listed at 19 to 80 nodes; w⁺ adds 4 to each.) So each side has at least 8 nodes, at least 22 from n = 47 on, and at least 27 from n = 57 on.

## 2. The count mod 2, with forcing

**Forcing.** *If the first (or last) spine node is a leaf on place 0, its neighbour is on place 0 of the other side. If that neighbour is a two-node, its other neighbour is on place 1.* The same with depths.

*Proof.* The edge with sum 0 joins the two places 0, so it is the only edge of the leaf. The edge with sum 1 joins a place 0 to a place 1. It is not at the leaf, so it is at the neighbour, which has just one other edge if it is a two-node; the other end is on place 1. ∎ (Here it stops: 0 0 0 does not occur, so the next node on the spine is no two-node. The rule could go on in the same way.)

*Known* nodes: the two spine ends and the nodes forced by them. For normal pairs with n ≥ 19 they are at different nodes and on different places: from below only p = 0 forces, from above only q = G − 1, and each side has at least 8 nodes.

**The count.** *In every α-labelling the places of all two-nodes add up to (|X| − 1)(|Y| − 1) mod 2.*

*Proof.* Add the n − 1 sums: every node counts its place as often as it has neighbours, so mod 2 the odd nodes remain, and their places add up to (n − 1)(n − 2)/2. All places add up to |X|(|X| − 1)/2 + |Y|(|Y| − 1)/2. The difference of the two numbers is (|X| − 1)(|Y| − 1), since n = |X| + |Y|. ∎

In a tail word the end of a leg of the body is an odd node on X, its middle is a two-node on Y, and neither is ever known (known nodes are spine nodes). So on X the sum over the two-nodes is known, mod 2, only when *all two-nodes of X are known*. On Y it is known only when *all odd nodes of Y are known*; it is then |Y|(|Y| − 1)/2 minus their places. This gives the exact meaning of the word in the theorem:

> **Excluded** = all two-nodes on X are known, all odd nodes on Y are known, and the places of all these nodes together are **not** ≡ |Y|(|Y| − 1)/2 + (|X| − 1)(|Y| − 1) mod 2.

By the count, an excluded pair is impossible. **This is parity with forcing, and nothing else.** No balance test (is the whole sum within reach?) is part of it. [`solve.h`](../../src/lobster/solve.h) does have a balance test; at 19 to 60 nodes it never fires, and the two tests agree on all 1,238,481 normal pairs (`agree`). It could not matter anyway: where a pair is met, no correct test can forbid it.

*Which words are concerned.* Only words where what stands beside the longest alternating stretch is, at each end, empty or one of 0, 1, 0 1, 0 0 1 (read inwards). (Listed at 19 to 80 nodes, 9,368 excluded normal pairs.) *A test case:* 0 0 2 0 2 … 0 2 0 0 with k legs has no two-node on X, no odd node on Y and |Y| = 2k + 1, |X| = 2k + 2; the right side is k(2k + 1) mod 2. So for odd k (7, 15, 23, … nodes) **every** pair is excluded: this is the family without α-labelling of [SCAN.md](../../src/lobster/SCAN.md) §3, and the theorem claims nothing for it.

**Lemma 1 (longer words).** *Let w be a tail word, n ≥ 19, and (p, q) a normal pair for w.*
1. *(p, q) is excluded for w exactly if (p, q + 4) is excluded for w⁺.*
2. *If (p, q) is excluded for w⁺, it is excluded for w.*
3. *If q ≤ G − 2, the converse of 2 holds as well.*

*Proof.* The new steps are put in away from the first three and the last three steps, so the known nodes and their neighbours are the old ones. The new nodes on X are odd nodes and those on Y two-nodes: the two lists "two-nodes on X" and "odd nodes on Y" do not change. The right side does not change mod 2 either: |Y|(|Y| − 1)/2 grows by 4|Y| + 6, and both factors of the product grow by 4. What is forced from below (p = 0) is the same in w and w⁺.
(1) The depth of q is the same, so the same nodes are forced from above, each 4 places higher.
(3) q is not on top, in w or in w⁺: the known nodes and places are the same.
(2) Only q = G − 1 is left. Then w may have more known nodes than w⁺. If (p, q) is excluded for w⁺, all nodes of the two lists are known there; in w they are known too, on the same places. So the sum is the same, and wrong. ∎

(Without q ≤ G − 2, part 3 is false: a place on top of w is no longer on top of w⁺, and an excluded pair can become free. At 19 to 60 nodes this happens 144 times, always with q = G − 1.)

*Turning.* Reading backwards changes nothing in the definition. Inside out, the forced nodes stay the same and each place becomes a depth. Let m be the number of two-nodes on X and k that of odd nodes on Y. The sum changes mod 2 by m(|X| − 1) + k(|Y| − 1). Counting the n − 1 edges at their ends on X, and then on Y, gives |X| − m ≡ k ≡ n − 1; so m ≡ |Y| − 1 and k ≡ |X| + |Y| − 1, and the change is ≡ (|Y| − 1)(2|X| + |Y| − 2) ≡ (|Y| − 1)|Y| ≡ 0. So a pair is excluded in all its turned forms or in none.

## 3. Cutting: q ≥ 12 and n ≥ 47

**Joining rule** (Kotzig). Cut w = x | y between two steps. Let Z be the side of the last step of x, z the number of nodes of x on Z, and g the number of nodes of x on the side of the last step of w. *If x has an α-labelling with its ends on p and z − 1 − d, and y one with its ends on d and q − g, then w has one with its ends on p and q.*

*Proof.* Keep the places of x and raise those of y by the number of nodes of x on the same side. The places fill both sides. The sums of x are 0, …, |x| − 2; those of y grow by |x| and become |x|, …, n − 2. The new edge has the sum (z − 1 − d) + (|x| − z + d) = |x| − 1. ∎

**Good cut** of (w, p, q), a normal pair with q ≥ 9: x and y have at least 19 nodes each; the pair (p, z − 1 − d) of x is normal and not excluded; the pair (d, q − g) of y is normal and not excluded, read forwards or backwards.

*Both pieces of a cut into parts of at least 19 nodes are tail words.* Each end of w has at most 9 nodes, so x contains all of a and at least 10 nodes, that is at least 5 steps, of the body: x = a + (part of the body). Likewise y = (part of the body) + e. For the same reason, putting 4 steps into the body of x, or of y, puts 4 steps into the body of w.

**Proposition A.** *For n ≥ 47 every normal pair with q ≥ 12 that is not excluded has a good cut.*

*Proof.* **47 to 54 nodes:** by program, 199,180 pairs, all have one (§8). **From n to n + 8:** let (p, q) be a normal pair of w⁺, not excluded, q ≥ 12.
* *q ≥ 16.* By Lemma 1.1 the pair (p, q − 4) of w is not excluded, and q − 4 ≥ 12. Take its good cut x | y with d, and use x⁺ | y with the same d. The last place of x and the number g both grow by 4. So the pair of y is untouched, and that of x⁺ is normal and, by Lemma 1.1, not excluded.
* *12 ≤ q ≤ 15.* Since G ≥ 22 in w, q ≤ G − 2, and by Lemma 1.3 the pair (p, q) of w is not excluded. Take its good cut and use x | y⁺ with the same d. The pair of x is untouched and the two places in y stay. The pair of y⁺ is still normal, and by Lemma 1.2 not excluded. ∎

This is why a good cut asks that y has one of its *places* (not depths) at most 2: the depths in y grow.

## 4. Repeating a block

Fix an α-labelling f of a tail word w, and a number t. An edge is *used* if its sum is below t. A node is *placed* if it is a spine end or has a used edge. A step is *finished* if all edges at its nodes are used. Suppose some step is not finished; let i be the first and j the last such step.

**The state at t** (with a number K):
1. α, β = lowest empty place on side 0 and on side 1; all occupied places above them, written relative to α and β;
2. t − α − β;
3. the letter and the side of step i, and of step j;
4. in the steps i, …, i + K − 1 and j, …, j − K + 1: which nodes are placed, and their places relative to α, β;
5. two conditions: the steps i, …, j alternate 0 and 2, and there are more than 2K of them, with no placed node outside the first K and the last K.

*States are equal* if 1 to 4 agree with the same K, and 5 holds for both. The number of unfinished steps is **not** part of the state.

**Pasting Lemma.** *Let (w, f) at t and (w\*, f\*) at t\* have equal states. Replace the steps i, …, j of w by the steps i\*, …, j\* of w\*. Keep the places of f on all steps before i or after j; on the new steps take the places of f\*, raised by α − α\* on side 0 and by β − β\* on side 1. This is an α-labelling of the new word W, and both spine ends are on the places they have in f.*

*Proof.* By item 3 the letters and sides fit at both seams, so W is the word of a tree with these sides, and it alternates where w did. Let Q be the set of placed nodes in the steps i, …, j of w, and Q\* the same for w\*. By items 4 and 5 there is a bijection Q → Q\*: count steps from i for the first K, from j for the last K. By item 4, *on Q\* the new places are those of f on Q* (†). In particular a spine end that lies in an unfinished step keeps its place.

*Places.* Take side 0. In w the occupied places at t are those of the finished steps and of Q; by item 1 they are 0, …, α − 1 and certain places above α. In w\* they are 0, …, α\* − 1 and the same places above α\*. The nodes of w\* that are not placed fill exactly the other places; raised by α − α\* they fill exactly the places that the occupied ones of w leave free. By (†) every place of side 0 is taken once. The same for side 1.

*Sums, edges at a step before i or after j.* All are used, so sum < t. If such an edge leads into step i or j, its end there is in Q, and by (†) its sum in W is the one in w.

*Sums, edges inside the steps i\*, …, j\*.* Each sum of w\* grows by (α − α\*) + (β − β\*) = t − t\* (item 2). An edge with sum below t\* has both ends placed, so both in Q\*; condition 5 leaves an empty step between the two groups, so both ends are in the same group and the matching nodes of Q are joined by an edge of w, with the same sum in W by (†), below t. The other way round it is the same. So these edges and those of the last paragraph have together exactly the sums 0, …, t − 1, once each. The edges of w\* with sums t\*, …, |w\*| − 2 are not used, so none is at a finished step: all lie inside i\*, …, j\*. In W they have the sums t, …, |w\*| − 2 + t − t\*, once each. There is no gap and no repetition, and since W is a tree with one node more than edges, the last sum is |W| − 2. ∎

**Lemma 2 (earlier states survive).** *In the situation of the lemma let t′ ≤ t be a sum at which (w, f) has a state with the same K. Then W has the same state at t′.*

*Proof.* By the lemma the edges of W with sum below t are those of w, with the same sums, joining the matching nodes. So at t′ the same nodes are placed, on the same places: items 1 and 2 agree. A step that is not finished at t is not finished at t′, and the first unfinished step of w at t′ is not later than i. The steps from there to i + K − 1 are the same in W as in w, and so are those from j − K + 1 to the last unfinished one. All nodes placed at t′ in unfinished steps lie in the first K and the last K of w's steps, and these steps are among the ones just named. So items 3 and 4 agree. There are more than 2K unfinished steps, because at t′ there are at least as many as at t. They alternate: those of w before i and after j do, and so do the pasted ones and the seams. ∎

**Proposition B (repeat).** *Let (w, f) have equal states at t and at t + 8. Then for every r ≥ 0 the word w with 4r more body steps has an α-labelling with the spine ends on the same places p, q. So has the word with 4 body steps fewer, the block taken out.*

*Proof.* Let W₀ = w. Given W_r with an α-labelling whose state at t is the common one, paste: the finished steps of w at t + 8, and the unfinished steps of W_r at t. The result W_{r+1} is α-labelled with ends on p, q, and by Lemma 2 (with t′ = t) its state at t is again the common one. By item 2, α + β is 8 larger at t + 8 than at t, so W_{r+1} has 8 nodes more than W_r. The number of steps added on the left is even, because the letter of step i is the same at t and at t + 8, and also on the right; steps come in pairs 2 0 of 4 nodes, so there are 4 more steps. Taking out: finished steps at t, unfinished steps at t + 8. ∎

## 5. 4 ≤ q ≤ 11 and n ≥ 73

**Proposition C.** *Every normal pair with 4 ≤ q ≤ 11 of a tail word with n ≥ 73 nodes is met or excluded* (given the theorem for fewer than n nodes).

*Proof.* **73 to 80 nodes, by program:** 119,552 pairs are not excluded. For 119,549 of them there is a stored α-labelling with equal states at some t and t + 8, whose word is the word asked, or has 4 body steps more, or 4, 8, 12, … fewer. By Proposition B they are met, and so are the same (p, q) for the word with 4r more body steps, for every r.

**The other three** are (2, 9), (2, 10), (2, 11) for w = 1 0 0 2 0 2 … 2 0 0 1 with 79 nodes. They have good cuts: x = 1 0 0 2 0 2 0 2 0 2 with ends on (2, 5), and y = the rest with ends on (4, 0), (4, 1), (4, 2). The step "12 ≤ q ≤ 15" of Proposition A uses only q ≤ G − 2, so it carries these cuts from n to n + 8 for ever. The pieces have at least 19 and fewer than n nodes.

**n ≥ 81:** take 8 nodes out of the body until 73 to 80 are left. Since q ≤ 11 ≤ G − 2 throughout, by Lemma 1.3 the pair is not excluded there either. Go back up. ∎

(These three are not special. The writer's program found blocks for them and left three others, so no pair is known to *need* a cut.)

## 6. The theorem

**Small sizes, by program.** *Every normal pair that is not excluded is met, for 19 to 46 nodes, and for 47 to 72 nodes with q ≤ 11.*

**Proof of the theorem.** By §1, §2 take a normal pair that is not excluded; induction on n.
* n ≤ 46, or n ≤ 72 and q ≤ 11: the small sizes.
* n ≥ 47 and q ≥ 12: Proposition A gives a good cut. Its two pieces have at least 19 and fewer than n nodes and ask for normal pairs that are not excluded. By induction they are met, and the joining rule gives (p, q).
* n ≥ 73 and q ≤ 11: Proposition C. ∎

## 7. Corollary: places at least 14 apart

*Let n ≥ 47, and let p, q differ by at least 14. Then (p, q) is met unless excluded.*

*Proof.* If one of them is at most 2 from an extreme, the theorem applies (after turning): the pair is not in a corner, where the places differ by at most 3 + 3 = 6. So let both be at least 3 from both extremes, and q > p (else read backwards). Then nothing is forced, and only the two ends are known.

A cut is *of kind (\*)* if both pieces have at least 19 nodes, d ≤ 2, the place p has depth at least 4 in x, q − g ≥ 4, and neither piece's pair is excluded. Turned inside out the pair of x is normal: its last node has depth d ≤ 2. The pair (d, q − g) of y is normal. So with a cut of kind (\*) the pair is met.

*47 to 64 nodes:* by program all 427,401 such pairs have a cut of kind (\*). *From n to n + 8, n ≥ 57:* let P, G be the sizes in w; so G ≥ 27, |P − G| ≤ 3, and 3 ≤ p ≤ P, 3 ≤ q ≤ G for the pair of w⁺.
* *q ≤ G − 4.* Then p ≤ G − 18 ≤ P − 4. Take the cut of (p, q) for w and lengthen y.
* *q ≥ G − 3 and p ≤ 6.* Then q − 4 − p ≥ G − 13 ≥ 14. Take the cut of (p, q − 4) for w and lengthen x with p fixed: the depth of p in x grows by 4, the depth d stays.
* *q ≥ G − 3 and p ≥ 7.* Take the cut of (p − 4, q − 4) for w and lengthen x, both depths in x fixed. (The two places are at least 3, and q − 4 ≤ G − 4, p − 4 ≤ P − 4.)

In w nothing is forced, so the pair used there is not excluded (the two lists and the right side of §2 do not change, and p, q change by 0 or 4). For y, Lemma 1.2 applies. For x turned inside out, Lemma 1.1 applies in the second case (depth d stays, the depth of p grows by 4) and Lemma 1.2 in the third (both depths stay). So the pieces stay not excluded, and the cut is again of kind (\*). ∎

What is left open for tails of at least 47 nodes: the corners, and the strip where both places are at least 3 from the extremes and differ by at most 13. The share of the strip goes to 0 as n grows. At 47 to 54 nodes some pairs with difference 12 or 13 have no cut of kind (\*), so 14 is what this cut gives, not a true limit: at 19 to 26 nodes all pairs in the strip are met ([`TAILS.md`](../../src/lobster/TAILS.md), **Observation**).

## 8. What is computed, and by whom

| Fact | Writer ([`src/lobster/`](../../src/lobster/)) | Referee A ([`work_lobster_tails_A/`](../../tools/meet/referee/work_lobster_tails_A/)) | Reader B ([`check_lobster_tails/`](check_lobster_tails/)) |
|---|---|---|---|
| small sizes (§6) | `tail`, `again`: 998,164 pairs, none open | `small`, `rest`, `loops`: 1,025,193 pairs, none open | `small` makes them, `read` and `blocks` test each from the definition: 965,904 pairs, none open (764,730 in my own file, 201,174 reached from referee A's blocks). For 44 to 46 nodes and q ≥ 12 I have the 59,289 cuts of §9 instead; together 1,025,193 pairs, the same number as referee A |
| cuts at 47 to 54 nodes (§3) | `tshift`: none missing | `cuts`: 199,180 pairs, none missing | `cuts cut`: 199,180 pairs, none missing, in the sharper form of §3 (both pieces normal) |
| labellings with a block, 73 to 80 nodes (§5) | `tailall`: all but 3 pairs, which have a cut | `loops`, `insert`: 119,549 of 119,552 | `blocks`: reads referee A's 119,549 labellings; all right by the definition of a graceful labelling, all states equal; reaches 119,549 of 119,552 |
| the three pairs (§5) | has blocks for them | `cuts`: cuts | `cuts one`: cuts |
| sizes of the sides (§1) | – | – | `cuts sides`, 19 to 80 nodes. One program, a list of at most 626 words per size |
| Corollary, 47 to 64 nodes (§7) | – | – | `cuts strip`: 427,401 pairs. **One program only** |

Tests of statements that are proved above (no step rests on them):

| Test | Result |
|---|---|
| Pasting Lemma and Proposition B: block taken out once, put in 1 to 12 times | 1,554,137 labellings with 36 to 184 nodes from the 119,549, and 4,044,209 from the 311,093 of §6; each tested from the definition, each word the right one, each state again the same: none false |
| Lemma 1 at 19 to 60 nodes | 2,476,962 comparisons, none against it |
| the steps n → n + 8 of §3, twice over | 517,912 pieces tested at 47 to 54 nodes, none false; for §7 2,564,406, none false |
| excluded pairs are impossible | every α-labelling of every tail word with 8 to 13 nodes: 9,426 labellings, 264 excluded pairs, none met |
| turning (§1, §2) | 589,986 pairs of the theorem at 19 to 30 nodes: each has a normal form, and all turned forms agree on "excluded" |
| does the check notice errors? | two places swapped in 1,232 labellings: 1,167 refused, the other 65 were not changed by the swap, see below; block marked one sum too late: 764 of 1,232 refused, the rest do have a block there |

*The swapped places:* in 65 of the 1,232 the two places were equal, so nothing had changed; every labelling that was really changed was refused.

My programs share no code with the other two (`agree` includes the writer's `solve.h` on purpose, to compare). They were written after I had read referee A's programs.

## 9. The repairs of referee A, and where they are

1. *The state was incomplete* (letters and sides; all unfinished steps in the body, strands apart): §4, items 3 and 5. The argument is now a lemma on pasting two labellings, with a proof; the fixed number K is new and is needed for Lemma 2.
2. *The number of unfinished steps:* not part of the state, said in §4. That "all n ≥ 73" starts at 73 is a matter of coverage: §5 asks for each word of 73 to 80 nodes itself, and the program counts words reached, not blocks found.
3. *"Lengthen x" needs a reason:* §1 Lengthening, §3 "both pieces are tail words".
4. *Weaker forcing cannot hurt:* Lemma 1.2.
5. *"Conversely away from the extremes":* Lemma 1.3, with the condition q ≤ G − 2 and the reason why it cannot be dropped.
6. *"Excluded" in two senses:* §2. It is parity with forcing alone.
7. *The count 121,856:* it counted words that read the same both ways twice. Different pairs: 119,552.

Also changed: 12 ≤ q ≤ 15 needs y with a small *place*; the good cut now asks this for every q, so both pieces are always normal pairs. Good cuts exist from 44 nodes on in this form (`cuts cut 44 46 12`: 59,289 pairs, none missing), so the searches with q ≥ 12 at 44 to 46 nodes could be dropped.

## 10. Not checked

* I did not run the writer's or referee A's programs again.
* The Corollary (§7) has one program and one reader: it is **not** covered by referee A. Until it is, it should not be entered with the theorem.
* §3 and §4 of TAILS.md (thresholds for all lobsters of class K, Luiz's questions).
* No new literature search.

## 11. Commands

`sh notes/proofs/check_lobster_tails/run.sh DIR` runs every line of §8 in the last column (about 1 minute on 4 cores). The labellings are in the scratch store: `lobster/lob_tails_refA_blocks.gz`, `lobster/lob_tails_refA_blocks59.gz` (referee A), `lobster/lob_tails_B_small.gz` (mine; made anew with `MAKE=1`, about 15 minutes).
