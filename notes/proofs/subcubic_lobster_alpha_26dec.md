# Which lobsters with at most 3 edges per node have an α-labelling (reader B)

**Theorem.** *Every lobster with at least 3 nodes and at most 3 edges per node has an [α-labelling](../../GLOSSARY.md#alpha-labelling), except*
* *five trees: `0PL`, `0CL`, `LCL`, `00CL`, `0PCL`, with 8, 9, 10, 10 and 12 nodes, and*
* *one family: `(0P)^k 0` with k odd, with 4k + 3 = 7, 15, 23, … nodes.*

*None of these has one.*

![the exceptions](../../figures/subcubic_alpha_exceptions.png)

**Corollary.** *Among lobsters with at most 3 edges per node and at least 15 nodes, the ones without an α-labelling are exactly the ones with the parity property (§8).* This is a yes, **for lobsters**, to Question 6.2.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012. The question for all trees with at most 3 edges per node stays open.

**Credit.** The method is Younso's: the four-letter words (the longest path as spine, letters 0 L P C, a cap at each end; §2), the ring lemma (§3), the numbered exits, and closing a finite table of labelled blocks all come from *A Finite Certificate for Graceful Labelings of Subcubic Lobsters* ([hexagon 2611.01156v1](https://hexagonmath.org/2611.01156v1), not peer reviewed), which claims **graceful** for all these lobsters. Its table was not seen here. What is added: the gap survives the ring step, so α start blocks give α; the exceptions; and a new table. Written first in [younso_table_check.md](../../tools/meet/referee/younso_table_check.md); [referee A](../../tools/meet/referee/subcubic_lobster_alpha_A.md) found it stands with one repair, made in §5.

**Verdict: proof complete, my check passes.** Computer-assisted.

**Helm note, 26 Dec 2026.** A further referee read the parts of this file that were new ([`subcubic_lobster_alpha_onB.md`](../../tools/meet/referee/subcubic_lobster_alpha_onB.md)): §7 by hand and by a separate complete search to 16 nodes, its own closure on the 1,031 rows (one loop, the same 30 words), 89,311 whole trees built and tested. It stands; its two wording repairs are made above and in §8. Entered as **Proved** (computer-assisted) in README §43.3.

| Part | How |
|---|---|
| Every such lobster is a word (§2), the ring step (§3), what the table means (§4), why a finite graph is enough (§5) | by hand |
| None of the exceptions has one: the family (§6) **and the five trees (§7)** | by hand; the five were a complete search before |
| Question 6.2.1 for lobsters (§8) | by hand, from the Theorem |
| 1,044 stored labellings are right | machine; each is one line that a person can test |
| The finite graph (19,619 states) closes | **machine only** |

The table is now 33 KB, stored [in the repository](check_subcubic_lobster_alpha/table.txt), and the check runs in 2 seconds. The status word is for the helm to enter.

## 1. Words

| Handle | Plain meaning | Example |
|---|---|---|
| **word** | the spine read from one end, one letter per inner spine node: `0` bare, `L` with a leaf, `P` with a path of 2 nodes, `C` with a node that has two leaves. A leaf (*cap*) is added at both ends | `0P0`: 7 nodes |
| **side, place** | the two colour classes; in each the nodes get places 0, 1, 2, …, once each | |
| **sum** | of an edge: place + place | |
| **sum form** | places such that the n − 1 sums are 0, 1, …, n − 2, once each | path a–b–c: a, c on 0, 1, b on 0 |
| **turning** | place x → (size of side) − 1 − x on both sides; the sum s becomes n − 2 − s | |
| **block** | consecutive spine nodes with what hangs on them; the first block has the left cap, a last block may have the right cap | |
| **exit** | the last spine node so far. Its number is a when it is a away from the outer end *of its own side* of the gap | label 0 or the largest label: exit 0 |
| **row** (w, a, b) | a labelled block for the letters w that takes exit a to exit b; a = S: first block, b = F: finished | |
| **served** | some chain of rows spells the word and ends finished or at exit 0 | |

**Sum form is the same as α.** Let the sides have k and n − k nodes. Give a node on place x of the first side the label k − 1 − x, and one on place y of the other side the label k + y. The labels are 0, …, n − 1, an edge of sum s gets length s + 1, and every edge is above the gap between k − 1 and k. The step can be read backwards.

## 2. Every such lobster is a word

Let T be a lobster (deleting all leaves twice leaves a path or nothing) with at least 3 nodes and at most 3 edges per node. Let x₀, …, x_{m+1} be a longest path; m ≥ 1.

* *What hangs at x_i reaches at most 2 steps.* Say it reaches 3. The path is longest, so there are also at least 3 nodes on each side of x_i along it. So x_i has three neighbours that each start a path of 3 nodes away from x_i. Deleting all leaves removes at most the last node of such a path. So after two rounds x_i still has three neighbours, and no path is left. Contradiction.
* x₀ and x_{m+1} are leaves, since the path is longest. Each inner x_i has at most one edge off the path, to a node with at most 2 more neighbours, all leaves. So x_i carries nothing, a leaf, a path of 2 nodes or a node with two leaves. ∎

A word and its reverse are the same tree, and a tree can have further words (`0PL` = `0C0`, `0CL` = `LPL`).

## 3. The ring step (Younso's lemma, with the gap)

![one ring step](../../figures/subcubic_ring_step.png)

**Lemma 1.** *Let A be a tree on I nodes with an α-labelling whose exit has number a. Let M be a block with n nodes in sum form (sums 0, …, n − 2), H the side of its first spine node e, D the other side (it may be empty), and e on place a. Join the exit of A to e. The new tree has an α-labelling, and if the last spine node of M is on place |X| − 1 − b of its side X, the new exit has number b.*

*Proof.* If the exit is above the gap, replace every label y of A by I − 1 − y. **This is decided by the side, not by the size of the label.** Now the exit has label a and is below the gap. Let k = |D|. New labels: k − 1 − x for place x in D, k + y for the old label y, k + I + x for place x in H.
* *Labels.* They fill 0, …, k − 1, then k, …, k + I − 1, then k + I, …, I + n − 1.
* *Lengths.* Old edges keep 1, …, I − 1. The joining edge has length (k + I + a) − (k + a) = I. An edge of M with sum s has length (k + I + x) − (k − 1 − x′) = I + 1 + s, so these are I + 1, …, I + n − 1.
* *Gap.* Keep the old gap, moved by k. D is below it and H above it, so all edges of M are above it; so is the joining edge, from an old low label to H; the old edges were.
* *Exit.* Place |X| − 1 − b has label b if X = D, and (I + n − 1) − b if X = H. Both are b from the outer end of its own side, which is what the next step needs. ∎

**Lemma 2 (last cap).** *If the exit has number 0, a leaf can be joined to it.* Turn so that the exit is below the gap, with label 0, and give the leaf the label I. The new edge has length I and is above the gap. ∎

**Start.** The first block, with its left cap, is in sum form; by §1 it has an α-labelling. With its last spine node on place |X| − 1 − b, the outer end of X is place |X| − 1 on either side (labels 0 and n − 1), so the exit has number b.

## 4. The table

A **row** (w, a, b) is a list of places for the block w, with the left cap if a = S and the right cap if b = F, such that: the places fill both sides; the sums are 0, 1, 2, …, once each; the first spine node is on place a (unless a = S); the last is on place |X| − 1 − b (unless b = F).

By Lemmas 1 and 2, **every served word is a lobster with an α-labelling.**

[`table.txt`](check_subcubic_lobster_alpha/table.txt) has 1,031 rows with a, b ∈ {S, F, 0, 1, 2, 3}: 172 start rows (6 of them also finished) and 859 others.

| letters in w | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| rows | 15 | 38 | 70 | 223 | 362 | 305 | 18 |

*Example.* The line `P S 1 0 1 1 0` is the start block `P`: spine node on 0, near and far node of the path on 1 and 1, cap on 0. Sums: 0 + 1, 1 + 1, 0 + 0, that is 1, 2, 0. The spine node's side has places 0 and 1, so the exit has number 1. It is the upper half of the picture; the lower half adds the row `L0 1 F`.

[`direct.txt`](check_subcubic_lobster_alpha/direct.txt) has 13 whole lobsters of 9 to 17 letters in sum form, with both caps.

## 5. All words at once: a finite graph

Read a word letter by letter. An **open pair** (a, u) says: exit a was reached at some point (S: the start), and u are the letters read since. The **state** is the set of open pairs for which u is a proper beginning of w for some row (w, a, ·). Other pairs can never be used again.

The next letter c turns each open pair (a, u) into (a, uc); for each row (uc, a, b) with b ≠ F it opens (b, empty); then useless pairs are dropped. The word read so far is served exactly when this last step used a row with b = F or reached exit 0. So the state after a letter depends only on the state before it and the letter. As u has at most 6 letters, there are **finitely many states**. The start state is {(S, empty)}.

**Computed** ([`check.py`](check_subcubic_lobster_alpha/check.py), part 2): 19,619 states are reached. Call a state *live* if some unserved word can still come after it.
1. 115 reached states are live. Four of them lie on a loop, and these four form **one** loop. It reads `0`, `P`, `0`, `P`, and no live state is entered from it but the next one on the loop.
2. The loop is entered only after `0P0P0P0P`. Once round, exactly one word is unserved, the one that ends in the second `0` of the round. So the unserved words that use the loop are `(0P)^k 0` for k = 5, 7, 9, …
3. The live states off the loop form no loop, so they give a finite list: `(0P)^k 0` for k = 1, 3, and 30 other words, the longest with 17 letters.

This is where referee A's repair belongs. The first argument looked for loops only after an `L` or `C`, so it missed the case "round a loop over `0`, `P` first, an `L` or `C` later". Here *every* loop of live states is found, whatever its letters, and item 1 says nothing live leaves the only one.

**The 30 words.** 19 of them have an α-labelling, stored in `direct.txt` for the word or its reverse. The other 11 are the readings of the five trees:

| tree | words |
|---|---|
| `0PL` | `0PL`, `LP0`, `0C0` |
| `0CL` | `0CL`, `LC0`, `LPL` |
| `LCL` | `LCL` |
| `00CL` | `00CL`, `LC00` |
| `0PCL` | `0PCL`, `LCP0` |

(The earlier list had 61 words with a labelling. It was made with rows of at most 6 letters; the 18 rows of 7 letters here take care of many.)

So every lobster of the Theorem outside the exceptions has an α-labelling. It remains to show that the exceptions have none.

## 6. The family has none

**The count.** *In sum form on sides of p and q nodes, Σ (deg v − 1)·place(v) = (p − 1)(q − 1).* Adding all sums counts each place as often as its node has edges: Σ deg·place = 0 + 1 + … + (p + q − 2). Subtract Σ place = p(p − 1)/2 + q(q − 1)/2. ∎ (**Classical** mod 2: Theorem 1.1 of Brinkmann et al.; the exact form is README §41, *balance rule*.)

In `(0P)^k 0` one side has the k + 1 bare spine nodes and the k near nodes of the paths, 2k + 1 in all, each with 2 edges. The other side has the k spine nodes that carry a path (3 edges), the k far ends and the 2 caps: 2k + 2 nodes with 1 or 3 edges. In the count the second side gives an even number, and the first gives 0 + 1 + … + 2k = k(2k + 1). The right side is 2k(2k + 1), even. So k(2k + 1) is even, and k is even. **For odd k there is no α-labelling.** ∎

## 7. The five trees have none

By hand; a complete search was used before. In each tree name the inner nodes. A *fork* is a node with two leaves of its own. Write A*i* and B*j* for the nodes on place i of side A and j of side B. Leaves add nothing to the count, a node with 2 edges adds its place, one with 3 edges twice its place. "Sum s: …" goes through the possible pairs A*i*, B*j* with i + j = s. Every sum 0, …, n − 2 must occur on exactly one edge.

**`0PL`** (8 nodes). u joined to s, h, t; s has the leaf c, h has the leaf l, t is a fork. A = {s, h, t}, B = {u, 4 leaves}. Count: s + h + 2t + 2u = 2·4. As s + h + t = 3: t + 2u = 5, so t = 1, u = 2, and u gives the sums 2, 3, 4. Sum 0 must be A0 and its leaf on B0, sum 6 must be A2 and its leaf on B4. The leaves of t are on B1 and B3, with sums 2 and 4 again. ✗

**`0CL`** (9). u joined to s, h, t; s has one leaf c; h, t are forks. Count: s + 2h + 2t + 2u = 2·5, so 2u − s = 4: (u, s) = (2, 0) or (3, 2). Turning swaps the two, so u = 2, s = 0. Sum 0: c is on B0. Sum 1: A0 has its two neighbours on B2 and B0; B0 is c, joined only to s. ✗

**`LCL`** (10). u joined to three forks on A0, A1, A2. Count: 2·3 + 2u = 2·6, so u = 3. Sum 0: a leaf of A0 on B0. Sum 1: B0 is taken, so a leaf of A0 on B1. A0 is full. Sum 2: A0 is full, and B1 and B0 are leaves of A0. ✗

**`00CL`** (10). Path c – v – u – w, and w joined to forks h, t. A = {c, u, h, t}, B = {v, w, 4 leaves}. Count: u + 2(h + t) + v + 2w = 3·5 with h + t = 6 − c − u, so **v + 2w = 3 + 2c + u**. By turning, c is 0 or 1.
* *c = 0.* Sum 0: v = 0, so u is odd. Sum 1: c is full, so A1 is joined to v: u = 1, w = 2. Sum 2: c is full; u is joined to B0 and B2, not B1; v is full. ✗
* *c = 1, u = 0.* v + 2w = 5 and v is odd. Sum 0: B0 is v or w, so w = 0, v = 5. Sum 1: u has no edge to B1, c none to B0. ✗
* *c = 1, u = 2.* v + 2w = 7; the forks are on 0 and 3. (v, w) = (1, 3): u–v and A0–w both have sum 3. (3, 2): c–v and u–w both 4. (5, 1): Sum 0 is a leaf of A0 on B0; sum 2: c and u do not go to B1, B0, so a leaf of A0 is on B2. The other leaves are on 3 and 4, joined to A3: sum 6, but c–v has sum 6. ✗
* *c = 1, u = 3.* v + 2w = 8; the forks are on 0 and 2. Sum 8: u is joined to B5, so v or w is 5. But w = 5 is too large and v is even. ✗

**`0PCL`** (12). u joined to v, p, w; v has the leaf c, p has the leaf l; w joined to forks h, t. A = {c, l, u, h, t} (places 0 to 4), B = {v, p, w, 4 leaves} (0 to 6). Count: 2(u + h + t) + v + p + 2w = 4·6 with u + h + t = 10 − c − l, so **v + p + 2w = 4 + 2(c + l)**. The legs (c, v) and (l, p) may be swapped. Sum 0 joins A0 to B0, sum 10 joins A4 to B6.

*c, l are not on 0 or 4.* By swapping and turning, say c = 0. Then v = 0. Sum 1: c is full, so u = 1. Now p + 2w = 4 + 2l, so p is even. Sum 2: c and v are full, so B1 is joined to u; it is w, and p = 2 + 2l. As l ≥ 2, l = 2 and p = 6. Sum 3: c and v are full, u is joined to 0, 1, 6, not to B2, and l is joined only to B6, not to B1. ✗

So {c, l} is {1, 3} or {1, 2} ({2, 3} is {1, 2} turned). Say c = 1.

*l = 3: v + p + 2w = 12,* and u, h, t are on 0, 2, 4.
* *u = 2.* A0 and A4 are forks, so B0 and B6 are not v or p. Sum 1: c is not joined to B0, so A0 is joined to B1; turned, A4 to B5. So A0 is joined to 0, 1 and one more, A4 to 5, 6 and one more, and w is common to both. If w ≤ 1, then 5 and 6 are leaves and v + p ≤ 4 + 3 < 10. If w ≥ 5, then v + p ≤ 2, but v, p ≥ 2. So 0, 1, 5, 6 are leaves and {v, p, w} = {2, 3, 4}; the count gives w = 3. The sums A0–w and u–w are 3 and 5. One of v, p is on 2, joined to c (sum 3) or to l (sum 5). ✗
* *u = 0* (u = 4 is this turned). A4 is a fork, so v, p ≠ 6, and one of v, p, w is on 0. If w = 0, v + p = 12, too large. So one of v, p is 0, and the other, x, has x + 2w = 12 with x ≤ 5: x = 2, w = 5 (x = 4 gives w = 4, taken). If v = 0, p = 2: p–l and u–w both have sum 5. If p = 0, v = 2: v–c and p–l both have sum 3. ✗

*l = 2: v + p + 2w = 10,* and u, h, t are on 0, 3, 4.
* *u = 0.* As before v, p ≤ 5 and one of v, p, w is on 0. If w = 0, v + p = 10, too large. If v = 0: (p, w) = (2, 4): p–l and u–w both 4; (4, 3): p–l and w–A3 both 6. If p = 0: (v, w) = (2, 4): u–v and p–l both 2; (4, 3): sum 1 fails, as u is joined to 0, 3, 4 and c only to B4. ✗
* *u = 3.* A0 and A4 are forks, so v, p are not 0 or 6. Sum 1: A0 is joined to B1, as above. Sum 9: A4–B5 or u–B6; the second means w = 6 and v + p < 0. So again A0 is joined to 0, 1 and A4 to 5, 6. As before, w ≤ 1 gives v + p ≤ 7 < 8; w ≥ 5 gives v + p ≤ 0; otherwise v + p + w = 9 and w = 1. ✗
* *u = 4.* A0 is a fork, so v, p ≠ 0, and sum 1 is A0–B1 again, so v, p ≥ 2. Sum 10: one of v, p, w is 6, and not w. If v = 6: p + 2w = 4, and (p, w) = (2, 1): p–l and w–A3 both 4; (4, 0): sum 9 fails, as u is joined to 6, 4, 0 and B6 = v is not joined to A3. If p = 6: v + 2w = 4, and (v, w) = (2, 1): sum 9 fails in the same way; (4, 0): u–v and p–l both 8. ✗

So none of the five has an α-labelling, and with §§2 to 6 this completes the argument for the Theorem. ∎

*Checked twice by machine.* [`check.py`](check_subcubic_lobster_alpha/check.py) part 4 searches the five trees (and `0P0`) completely, node by node; the two earlier searches made the sums 0, 1, 2, … in turn. [`five.py`](check_subcubic_lobster_alpha/five.py) lists all places that satisfy the counts above. Both find nothing.

## 8. Question 6.2.1, for lobsters

A tree has the **parity property** (Brinkmann et al. 2012) if on one side all nodes have an odd number of edges, on the other all have an even number, and m(m − 1)/2 and n(n − 1)/2 have different parity, where m is the size of the odd side and n the number of nodes. Such a tree has no α-labelling (their Theorem 1.1). Their question, in our words (its exact text is not in our notes; we have it through Luiz's thesis, p. 92): for at most 3 edges per node and at least 15 nodes, is that the only reason?

**Lemma 3.** *A lobster with at most 3 edges per node has the parity property exactly when it is `(0P)^k 0` with k odd.*

*Proof.* Let the odd side O have only nodes with 1 or 3 edges, the even side only nodes with 2. No two neighbours are both odd. An `L` puts a leaf beside a node with 3 edges, a `C` puts two nodes with 3 edges side by side; so there are only `0` and `P`. A `0` has 2 edges and a `P` has 3, so spine neighbours differ and the letters alternate. A cap is odd, so the first and the last letter are `0`. This leaves `(0P)^k 0`, k ≥ 0. It has m = 2k + 2 and n = 4k + 3. The parities are those of (k + 1)(2k + 1) and (4k + 3)(2k + 1), that is of k + 1 and 1. They differ exactly when k is odd. ∎

By the Theorem, a lobster with at least 15 nodes and no α-labelling is in the family, as the five trees have at most 12. With Lemma 3 this is the Corollary. ∎

## 9. My check

```sh
cd notes/proofs/check_subcubic_lobster_alpha
python3 check.py          # 2 s, standard library only; ends with "all checks passed"
python3 five.py           # under 1 s
python3 mutate.py 60      # 25 s: does check.py notice a damaged table?
```

| Part of `check.py` | Result |
|---|---|
| 1. every stored labelling, from the definition | 1,031 + 13 right |
| 2. the graph of §5 | as stated there |
| 3. whole trees built by Lemmas 1 and 2, tested for labels, lengths, gap and shape | 5,716 built: all words of 1 to 6 letters and 268 longer ones, to 450 nodes, except the exceptions |
| 4. complete search, node by node | none of the five and not `0P0` |

*Damage test.* Each of the 1,031 rows was dropped in turn: the check failed every time. Two places swapped in one row: noticed for 56 of 60 rows; the other 4 swaps passed the row test, so they gave another right labelling (two leaves on the same node, for instance).

*Independence.* `check.py` was written before I opened `closure.py` or `alpha_left.py`; neither has been opened since. The method and the description of the graph were known to me from the two reports. With the referee's full table of 108,880 rows (at most 6 letters) an earlier version of my program, with the same graph, gives his 72 words. My first small table was wrong: the program that shrinks tables overlooked a dead end, and `check.py` caught it.

*Where the rows come from.* From the [referee's search](../../tools/meet/referee/work_subcubic_alpha_A/rows.cpp) (scratch store, `deg3rows/refA_*.gz`), thinned out by [`shrink.cpp`](check_subcubic_lobster_alpha/shrink.cpp). The proof does not depend on either.

## 10. Own lead: how small can the table be?

| Table | Rows | Gives |
|---|---|---|
| Younso's, as stated in his paper | 6,104 | graceful |
| referee A's, to 6 letters | 108,880 | α, 72 words left over |
| this one | 1,031 | α, 30 + the family left over |

* **No row of the stored table can be dropped** (§9): each one is needed for the check to close. Another choice of rows may be smaller: four runs of `shrink` ended between 1,021 (exits up to 4 allowed) and 1,103. Only the stored table was put through `check.py`.
* **Only 5 letters per block does not seem to work, even with more exits.** With all rows of at most 5 letters found for exits 0 to 7, 6,828 words of 7 to 15 letters were met that no chain serves, and the number was still growing with the length. The searches for rows were cut short at a step limit, so this is evidence, not a proof.

## 11. Not covered

* No hand argument for §5. It would need a rule that picks the rows, and none was seen.
* Whether the statement is new. The searches in the two earlier reports found α only for part of the class (Luiz, Campos and Richter 2019) and by computer to 36 nodes (Brinkmann et al. 2012). I made no new search.
* Younso's own table, and his claim itself. The Theorem gives graceful labellings for all but the exceptions, without his table.
