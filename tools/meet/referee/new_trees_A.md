# Referee A on the new graceful trees from the placement theorems (26 Dec 2026)

**Verdict: Theorems 1 to 5 and the consequence stand; repairs to the text only (§1).** No gap, no counterexample. **Three statements can be made stronger with what README §43.1 already has** (§3; my text, one reader: **Conjecture**):

* *Theorem 3:* from 19 nodes instead of 27, without the condition on the marked node, the middle piece may be a lobster, and the bound "G + 2 − ⌊26n/100⌋" becomes **G − 1**, the most the rule can ever give.
* *Theorem 2:* a piece that hangs by its two spine ends drops out of the comparison of sizes, so such rows may shrink.
* *Theorem 4:* from 19 nodes, and the excluded lobsters shrink to one caterpillar word and one family, where the place is truly impossible.

Under review: [`new_trees_from_placement_26dec.md`](../../../notes/new_trees_from_placement_26dec.md). README §42 and §43 are taken as **Proved**. My programs: [`work_new_trees_A/`](work_new_trees_A/), written from the text and run before I opened `src/newtrees/`.

| Weak place of the brief | Verdict |
|---|---|
| Theorem 1 | **stands**; complete tables at 16 and 17 nodes, joins at \|B\| = 2s and 2s + 1 |
| 1. Theorem 4 | **stands**, reading of Lemma 1 right; one wording repair (R1) |
| 2. Theorem 3 | **stands**; its condition on the marked node is not needed, its bound is only a limit of the theorem used |
| 3. Theorem 2 | **stands**; one sentence missing for the α form (R2) |
| 4. odd node | **right**: one two-neighbour node and all others with 1 or 3 edges gives n odd, so never with equal colours. It is excluded where it must be |
| 5. class in plain words | **right**: complete search over all good words of 16 and 17 nodes; every place of every node occurs, the odd node on odd places aside |
| 6. α statements | **stand**; now run: 112,730 α joins with y's colour of exactly s nodes |
| 7. consequence | **stands**; "3/5 plus one" can be 3/5 plus 2/5 (R4) |
| 8. zigzag wording | 288 of 576 **confirmed** by a second program; the wording is fair, one clause to add (R5) |
| 9. Theorem 5 | **stands**, both values of c, k/2 odd included; credit as in the note |
| §7 no tree in common | **stands** given the note's account of the paper; second program, same two cases left at 15 nodes, none from 16 on |

## 1. Lines to repair

1. **R1, Theorem 4.** "strictly alternating *leg, bare, leg, …*" must say *starting with either letter*. (Better: use the exact list of §3.)
2. **R2, Theorem 2, simplest case, "every step keeps the α-labelling".** This cannot be cited from the α form of Theorem 1: that asks for at most s nodes of y's colour in B, and B, the row so far, is larger. What is used: *turn the row so that y is a high node; y stands at most s′ − 1 places from the top, because the last caterpillar has the outermost numbers.* State the α form of Theorem 1 by y's **place**, not by the size of its colour; then it can be cited.
3. **R3, Theorem 3.** Delete "a marked node that is not next to an end", and the reason "because the marked node not next to an end has no forced place". A forced place needs a spine end that is a leaf; here both ends carry a leaf (letter 1), so nothing is ever forced and any marked node will do. (42 of the 208 test joins had marked nodes only next to an end.)
4. **R4, consequence.** \|A\| ≥ 3(N − \|A\|)/2 + 1 gives \|A\| ≥ (3N + 2)/5.
5. **R5, §3.** `zigzag_only.py` keeps one way of cutting the tree into three pieces, joined at spine nodes, and one kind of labelling. Add "with this cut" to the sentence and the table row.
6. **R6, status paragraph and §6.** Statement N is called one-program in its file but is **Proved** in README §42; cite the README.
7. **R7, §7, last claim** (y in H, s ≥ \|Y\|): right, but it rests on "X keeps the lowest, Y the highest numbers" as reported from the paper. I had no copy; nor could I check that in every named tree T all leaves are equally far from the root.

## 2. The attack

**Joining rule, Theorem 1.** Re-derived; the three groups of lengths are 1 … b − 1, b, b + 1 … b + \|A\| − 1. If \|B\| ≤ 2s, the smaller distance is at most s − 1. If y's colour has at most s nodes and y is high, the distance is y's place.
**Theorem 2.** Both colours of the last piece lie at the two ends of the numbers, so it does not matter which colour y has, nor whether the drawing was turned.
**Theorem 3.** a on place 0 has the number 0 or the largest one, whichever colour it has, and after B is tucked in still has. O is asked for its last place; that place is even for the odd node (its side has odd size).
**Theorem 4.** For q ≥ 1 one of p = 1, 2, 3, 4 differs from q; for q = 0 take p = 5, which exists. The top place needs no other case: (p, top) is a pair of the theorem, and Lemma 1 counts the nodes forced from above as known.
**Theorem 5.** The low nodes get c, c + 2, …, k − 2 + c and 1 − c, …, k − 1 − c: together 0 … k − 1, because k is even. The inner lengths 2k − 1 − 2c − 4f run through one class mod 4 when positive and the other when negative: all odd numbers up to 2k − 1. Only k even is used, not k/2. An old edge may hang on either node of its pairs; both cases give 2\|f(y) − f(z)\|.
**§7.** By hand: beyond S, a side of a caterpillar has at most 5 nodes, 9 if x is a leaf there; so at most 4 + 5 + 9 = 18. For the lobsters 4 + 8 + 9 = 21 (the note says 23). Lobsters of 19 to 24 nodes (§3) are not covered by this claim.

| Test (every tree tested from the definition; 0 wrong, 0 missing) | Count |
|---|---|
| Good words of 16 and 17 nodes, all; 198 of 395 with 18; 61 of 3,674 with 24: (node, place) met | 112,730 |
| Theorem 1 at \|B\| = 2s, at 2s + 1, α form with exactly s nodes | 112,730 each |
| Theorem 2: rows with \|T₀\| = 2s₁, y in its middle, s′ = s in 309 of 420 joins, 42 with a smaller piece than before | 120 rows, to 160 nodes |
| Theorem 3: at the note's bound; at G − 6 | 120; 120 |
| Theorem 4: 155 lobsters of exactly 25 nodes, every place, \|B\| = 2s | 1,998 |
| the same, 150 lobsters of 19 nodes (§3) | 1,462 |
| Theorem 5: doubled once, all nodes and places; twice, a sample; joins with \|B\| = \|A\|, half of them α | 6,568; 5,200; 13,136 |
| Even paths to 18 nodes: only the path of 6 misses a place | complete |

The writer's `join.py`, `zigzag_only.py` and `lm_check.py` run and give the numbers of the note.

**Is a condition real, or a limit of the method?**

| Condition | Answer |
|---|---|
| odd node not joined | real for the rule on odd places; if y can be put at an even distance ≤ s − 1, the odd node may be joined too |
| \|B\| ≤ 2s | limit of the method. **Observation** (all trees on n ≤ 14 nodes, [`near.cpp`](work_new_trees_A/near.cpp)): every node of every tree can get a number at distance **0 or 1** from an end. 53 of 72,139 (tree, node) pairs at 4 to 14 nodes need the 1. No literature search made. *Added by reader B: **Fails** at 15 nodes, two stars with 9 and 3 leaves ([§12](../../../notes/proofs/new_trees_B_26dec.md))* |
| s′ ≤ s_i in Theorem 2 | limit of the method (§3) |
| bound of Theorem 3 | limit of the theorem cited (§3) |
| lobsters excluded in Theorem 4 | partly real: exact list in §3 |

No joined tree can "truly fail" without refuting the conjecture; what can fail is the place asked for.

## 3. Stronger forms (status: Conjecture, one reader)

"Letters": 0 bare, 1 with a leaf, 2 with a leg of 2 nodes; no 0 0 0. **Caterpillars are included** (letters 0 and 1), which the note did not use. T is the theorem of README §43.1.

**S3 (middle piece).** *Let A be such a word with n ≥ 19 nodes, a and b its first and last spine node, G the number of nodes with b's colour. Suppose the count mod 2 excludes no pair (Lemma 1: from 25 nodes on, unless the word without three letters at each end is all 1, or 2 and 0 in turn; and never if both ends are 1 and the word has a 0 and no 2). Join b to a node y of a graceful tree B at distance at most G − 1 from the nearer end, and a to any node x′ of a good caterpillar O, not the odd node, with at least 6 nodes of x′'s colour. The new tree is graceful.*
*Proof.* Let d be the distance of y and q = G − 1 − d. By T there is an α-labelling with b on q and a on p, where p = 0 if q ≥ 5, p is one of 1, 2, 3, 4 different from q if 1 ≤ q ≤ 4, and p = 5 if q = 0. After B is tucked in, a is p places from an end, and p ≤ 5. Join O by the rule. ∎ If d ≤ G − 6, then p = 0, and any O works, by its odd node too.
*Why never excluded with ends 1:* nothing is forced; an inner 1 puts a node with 3 edges on its own side and a leaf on the other, both unknown; an inner 0 is an unknown two-neighbour node.

**S2 (rows).** *In Theorem 2 the condition s′ ≤ s_i may be replaced by: A_{i−1} is a piece as in S3, hung by its two spine ends, and s_i ≥ 6.* So middle pieces may be lobsters and may get smaller. Tested: 140 rows, 274 middle pieces with sizes going down, 120 of them with q ≤ 4, to 161 nodes, 0 wrong ([`lead.py`](work_new_trees_A/lead.py)).

**S4 (one spine end x, read as the last letter).** *With n ≥ 19, x takes every place of its side, except for the words 0 1 1 … 1 (x takes the even places only) and the words that begin with 1 or 0 0, go on 2 0 2 0 …, and end …2 0, …0 2, …2 1, …2 0 0, …2 1 0 or …2 1 0 0. There the count mod 2 does, depending on the size, the following: endings …2 0 and …0 2, x misses every second place; …2 1 and …2 0 0, x takes no place at all (n ≡ 7 mod 8 in all cases seen) or every place; …2 1 0 and …2 1 0 0, x misses exactly the lowest and the highest place, or none.* So Theorem 4 holds for all other words from 19 nodes on.
Evidence: [`par4.cpp`](work_new_trees_A/par4.cpp) reads every word of 19 to 24 nodes (793,517) and every word "3 letters, stretch, 3 letters" of 25 to 62 nodes (36,593): a place is missing only for these words, and then **no** p at all escapes the count. Larger sizes: Lemma 2 of the proof of T. By hand (sketch): if the first letter is 1 or 2, changing p by one changes the count, unless some node with 1 or 3 edges is unknown (nothing excluded) or all of that side are known; that leaves only 1 2 0 2 0 … . If it is 0, the second letter must be 0 and the third 2: the same tree. The core 1 1 1 … leaves only 0 1 … 1.
Complete searches agree on small cases: 1 2 0 2 0 2 0 (14 nodes) odd places only; 1 2 0 2 0 2 0 0 (15 nodes) no place at all; 0 1⁹ (19 nodes) even places only.

## 4. README 43.2 and 43.3, entered after the brief

* **43.1 is the one that widens the joins** (§3), not 43.2.
* **43.2, middle theorem from 23 places.** Changes none of Theorems 1 to 5. It adds one: *a lobster L of 43.2 may stand between any tree P with an α-labelling, joined by a node at depth e, and any graceful tree B, joined by a node at distance d, if the places e of one spine end and G − 1 − d of the other are both at least 23 from the ends of their sides* (17 if both ends are on one side; different places). The proof is the rule, twice. In S3 the outer piece had to be a caterpillar in which every node takes every place; here it is any α-tree. With 43.1 also e ≤ 4 is allowed; places 5 to 22 stay open.
* **43.3, α-labellings of all lobsters with at most 3 edges per node.** Changes no statement. It supplies B: *every such lobster, the listed exceptions aside, may be joined by any node y to any node (not the odd one) of a good caterpillar with s at least the size of y's colour in B, and the result has an α-labelling.* It cannot supply A: it places no chosen node.

## 5. Commands

```sh
cd tools/meet/referee/work_new_trees_A && g++ -O2 -o /tmp/solve solve.cpp && g++ -O2 -o /tmp/par4 par4.cpp && g++ -O2 -o /tmp/near near.cpp
python3 t1.py 16; python3 t1.py 17; python3 t1.py 18 2; python3 t1.py 24 60      # Theorem 1; each under 2 minutes
python3 t2.py 1 60; python3 t2.py 2 60; python3 t3.py 1 60; python3 t3.py 2 60   # Theorems 2, 3
python3 t4.py 25 150 1; python3 t4.py 25 5 9; python3 t4.py 19 150 2; python3 t5.py 1; python3 t5.py 2    # Theorems 4, 5
python3 lead.py 1 70; python3 lead.py 2 70; python3 lm.py 15 16 17 18 19; python3 zig.py; python3 miss.py 12020200
for n in 19 20 21 22 23 24; do /tmp/par4 all $n; done; /tmp/par4 stretch 25 40; /tmp/par4 stretch 41 62; /tmp/near 14
```

Not tested: sizes from 14,000 nodes; Theorem 4 for caterpillars outside the two-ahead class by `t4.py` alone (its words are drawn from all three letters); the bridge of §4 (argument only).
