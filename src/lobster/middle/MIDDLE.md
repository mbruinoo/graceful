# Both spine ends in the middle: the argument

**What is argued here.** Take a lobster whose spine nodes are bare, or have one leaf, or one leg of 2 nodes, with no three bare spine nodes in a row. Suppose the spine nowhere has a *regular stretch* of 6 nodes: 1 1 1 1 1 1, or 2 0 2 0 2 0, or 0 2 0 2 0 2.

> **Middle statement.** Every pair of places (p, q) for the two spine ends, both at least 1,000 places from the extremes, is met by an α-labelling. No pair is excluded.

**Status: Conjecture** (argued, not refereed). By hand: §2 to §5. By program: nine small linear programs (§5), a table-free walk through 296 states (§4), and the finite check of §6. The check of §6 is complete: 146 sizes, 1,115,369 branches, none open. The bound 1,000 is far from sharp: on sampled words the argument already works at 50 (§7). Everything stands on [Statement T](../../../notes/proofs/lobster_anyletters_26dec.md) (**Proved**).

![which pairs of places are settled](../../../figures/lobster_middle_map.png)

**For a referee: Part 1 (§2) stands alone** and needs nothing after it.

![one lobster in four pieces, stacked](../../../figures/lobster_middle_stack.png)

## 1. Words

As in [the overview](../../../notes/lobster_middle_26dec.md) §1. In short: a *word* is the spine read from one end (letters 0, 1, 2). *Side 0* is the side of the first spine node; a(x), b(x) are the nodes of a piece x on side 0 and side 1. Places are counted from the outside in, depths from the inside out. An α-labelling with n nodes has edge sums 0 … n − 2, once each.

| handle | meaning |
|---|---|
| **t(x)** | nodes of x on the side of the last spine node of the whole word |
| **parity-type** | a word whose middle, without three letters at each end, is only 1s, or only 2s and 0s in turn (2 0 2 0 … or 0 2 0 2 …) |
| **low pair** | a pair of T counted from the bottom: the smaller place is at most 4, and if it is 0 the larger is at least 5. *High pair*: the same for depths |

**Facts used.**
* **F1** (T). A piece with at least 25 nodes that is not parity-type has an α-labelling for every low or high pair of places that exist; the two places differ if the ends are on one side. (Reader B's Lemma 1 needs the 25: only then "excluded" implies parity-type.)
* **F2.** In a word with at least 19 nodes a side with a spine end has at least 7 places (reader B, §1); every side has at least 6.
* **F3** (slope). For every run of neighbouring letters b ≤ 2a + 1 and a ≤ 2b + 1. *Reason:* b − 2a is +1, −1, 0 for a letter 0, 1, 2 on side 1 and −2, −1, −3 on side 0. The sides alternate, so the sum is at most 1.
* **F4.** Without a regular stretch of 6 letters a parity-type word has at most 9 + 11 + 9 = 29 nodes.

## 2. Part 1: one cut

> **Cut statement.** Let w = x y, both pieces with at least 25 nodes and not parity-type. Put δ = a(x) − 1 − p and ε = q − t(x). If δ ≥ 0 and ε ≥ 0, and it is not the case that one of them is 0 and the other at least 5, then w has an α-labelling with its spine ends on p and q.

*Proof.* Give x the lowest places and y the rest. The sums inside x are 0 … |x| − 2, those inside y are |x| … n − 2. The cut edge must take |x| − 1. If the last node of x has depth d in x, and the first node of y has place e in y, the cut edge has sum |x| − 1 − d + e. So e = d is needed, and enough.

The first node of x is on p, which is depth δ in x; so δ < a(x), and in the same way ε < t(y). The last node of y is on q, which is place ε in y. So we need a d such that (δ, d) is a high pair for x and (d, ε) is a low pair for y.
* *δ, ε ≥ 1:* every d in 1 … 4 gives such pairs, except d = δ if the ends of x are on one side, and d = ε if the ends of y are. Two values are left.
* *δ = 0 or ε = 0, both at most 4:* take d = 5. It exists by F2 and differs from δ and ε. The smaller entry of each pair is at most 4, and where it is 0 the other is 5. ∎

> **Corollary (same side).** Let the word have an even number of steps between its spine ends, so that both are on side 0, and let A be the number of nodes on side 0. If q ≥ p + 2, p ≥ 16 and q ≤ A − 17, then (p, q) is met, provided no first or last part of the word with at least 25 nodes is parity-type. For p > q the same holds with p ≥ q + 2, q ≥ 16 and p ≤ A − 17 (read the word backwards).

*Proof.* Here t = a. Read a(x) for longer and longer x: it grows by 0, 1 or 2 per letter. So it takes one of any two neighbouring values.
* If q − p ≤ 5: it takes a value v in {p + 1, p + 2}, and v ≤ q. Then δ = v − 1 − p and ε = q − v are both between 0 and 4.
* If q − p ≥ 6: it takes a value v in {p + 2, p + 3}, and v ≤ q − 1. Then δ, ε ≥ 1.

Sizes: x has at least p + 1 ≥ 17 nodes on side 0, and y has A − v ≥ A − q ≥ 17. By F3 each has at least 8 on side 1, so at least 25 in all. ∎ (The first version asked for 24 and 26; 16 and 17 are referee A's.)

**q = p + 1.** *Condition: no part of the word with at least 25 nodes, inside it or at an end, is parity-type.* If some x has a(x) = p + 1, the Cut statement applies with δ = ε = 0, for p ≥ 16 and q ≤ A − 17. Otherwise the count jumps from p to p + 2 at a letter 2. Two programs close that case with no branch open:
* referee A's, for **p ≥ 36 and q ≤ A − 36**: it asks the long pieces only for places up to 5, so their sizes never enter ([report](../../../tools/meet/referee/lobster_middle_cut_A.md), §3);
* [`zones.cpp`](zones.cpp), mode S, 5,280 branches, with other layouts, for places from about 700 on (see §6, *Why the large sizes do not matter*).

For p from 16 to 35 (and the same distance from the top) the jump case is not shown.

**Referee A on this part: stands with repairs** ([report](../../../tools/meet/referee/lobster_middle_cut_A.md)); the repairs are made above.

## 3. Part 2: four pieces

> **Four-piece statement.** Let w = x N M y with x the first letter. Suppose
> 1. N, M and y have at least 25 nodes and are not parity-type;
> 2. a(M) = p, and q₁ = q − t(M) − t(x) satisfies 0 ≤ q₁ < t(y); if q₁ = 0, then x has a node on the side of M's last spine node;
> 3. a(M) ≥ b(y) + b(x) + 1 and b(M) ≥ a(y) + a(x) + 1;
> 4. b(N) ≥ a(y) + a(x).
>
> Then w has an α-labelling with its spine ends on p and q.

*Proof.* Stack M, x, y, N: M gets the lowest places, then x, then y, and N the highest. The free sums are |M| − 1, |M| + |x| − 1 and |M| + |x| + |y| − 1. Label x by itself with its spine node on 0 (all sums right, for each of the three letters). Then the first node of w is on a(M) + 0 = p.

*Links.* Let N's first node be on place g of N and its last on place 0 of N. Let M's first and last nodes have depths d₁, d₂ in M. Let y's first node be on h and its last on q₁, which puts the last node of w on q. Let s be the side of N's last node, s′ the other side, v the side of M's last node; write z_s for the nodes of a piece z on side s.
* x to N takes the third free sum exactly when g = a(y) + a(x) − 1.
* N to M takes the first exactly when d₁ = x_s + y_s.
* M to y takes the second exactly when h = d₂ + x_v.

*Choice.* If q₁ ≥ 1: take h in {2, 3} different from q₁, and d₂ = h − x_v. If q₁ = 0: take h = 5 and d₂ = 5 − x_v. Since x_v ≤ 2, and x_v ≥ 1 when q₁ = 0, we get 0 ≤ d₂ ≤ 4.

*The pieces.*
* **N**: (g, 0) with g ≥ 6 by F2, and g ≤ b(N) − 1 by 4. A low pair.
* **M**: depths (d₁, d₂) with d₁ ≥ 6 by F2, and d₁ ≤ M_{s′} − 1 by 3; d₂ ≤ 4. A high pair with different entries.
* **y**: (h, q₁). If q₁ ≥ 1, both entries are at least 1, h ≤ 3 and h ≠ q₁. If q₁ = 0, h = 5. A low pair; h exists by F2.

F1 labels each. ∎

This replaces the program `stuck.cpp` of the overview: nothing here depends on letters, except through a(M) = p.

## 4. Which windows are good

§2 settles the case of both ends on one side. From here on they are on opposite sides (t = b), and w has no regular stretch of 6 letters.

For a letter i let the **window** M′ᵢ be the shortest run of letters from i with more than p nodes on side 0. It is **light** if it has at most q nodes on side 1, else **heavy**. Call i **good** if some run M from i has a(M) = p and b(M) ≤ q − 1.

*A good i gives condition 2.* If x is a letter 0, then b(x) = 0 and q₁ ≥ 1. If x is 1 or 2, then b(x) = 1, so q₁ ≥ 0, and x has nodes on both sides.

> **Window lemma.** Among 7 neighbouring light windows one is good, and M is M′ without at most 4 last letters.

*By program* ([`slide_small.py`](slide_small.py), no table, no use of T): the state is the two sides, how far a(M′) is above p (1 or 2), how far b(M′) is below q (cut off at 4), and the last four letters. Of the light states 296 are not good. The longest run through them is 5 windows, apart from one endless one; with regular stretches of 6 letters forbidden it is 6.

*The endless one, by hand.* Let V be the values a takes along the word. If no run from any i of a stretch has exactly p, then v in V forces v + p out of V. Neighbouring values v, v + 1 in V would leave two neighbouring gaps, but a never grows by more than 2. So a grows by 0 or 2 there: every letter on side 0 is a 2 and every letter on side 1 a 0. The stretch is 2 0 2 0 …. This is the exact form of the exception in the first version.

## 5. There is always room in one reading

Suppose the Cut statement does not settle (p, q), neither for w nor for w read backwards. Then:
* **C0** the first window is heavy;
* **C1** no end z of the word has a(z) ≤ p and b(z) ≥ q + 1.

*Reason for C0.* Let x be the first window and suppose b(x) ≤ q. Then δ = a(x) − 1 − p is 0 or 1 and ε ≥ 0. The Cut statement applies unless δ = 0 and ε ≥ 5. In that case add letters to x until a(x) ≥ p + 2: one or two letters, and b grows by at most 2, so ε ≥ 3. Now it applies. C1 is C0 for the word read backwards: there z is the beginning, δ = b(z) − 1 − q and ε = p − a(z).

Count places from the bottom or from the top, whichever makes p + q ≥ n/2 − 1.

**Reading 1** uses windows with p nodes on side 0 and slides right. Take the last i such that the end of the word from i on has at least q + 30 nodes on side 1, and the part y after M′ᵢ has at least 30 nodes. Look at the seven windows up to this i.
* If one of them is heavy, then the last heavy window has at most 145 nodes after it: case **near the end**, §6. (Its rest has at most 30 + 16 + 2 nodes on side 1, or at most 90 nodes in all; use F3.)
* If all are light, take a good one. Conditions 1 and 2 hold: M and N are long, y has 30 nodes or more, and q₁ < b(y) because of the 30. What can fail is **room**, conditions 3 and 4.

*If y has fewer than about 90 nodes there is room*, since p, b(M) ≥ (p − 1)/2 and b(N) are all large. Otherwise the end of the word from i on has q nodes on side 1, up to a bounded error.

**Reading 2** is reading 1 for the word backwards.

> **Room lemma.** If all four distances (p and q from both extremes) are at least 1,000, then reading 1 or reading 2 has room.

*Proof.* Reading 1: M = (p, q − v), y = (u, v), N the rest. Reading 2: a beginning y′ = (u′, v′), then M′ = (p − u′, q), then the rest N′. No room means

| reading 1 | reading 2 |
|---|---|
| **A** v ≥ p | **A′** u′ ≥ q |
| **B** u ≥ q − v | **B′** v′ ≥ p − u′ |
| **D** u ≥ b(N) | **D′** v′ ≥ a(N′) |

The end M y and the beginning y′ M′ have together 2(p + q) + u + v′ ≥ n nodes, so they overlap in a run O. N is longer than y′: otherwise B ≤ q + v′, so nothing on side 1 follows y′ M′, but A − p nodes on side 0 do, against F3. In the same way the rest after y′ M′ is longer than y. So N = y′ N₀, M′ = N₀ O and M = O R₀, and F3 holds for all these pieces.

*The central case B and B′, without the bounded errors.* Let N₀ = (α, β). Then R₀ = (α + u′, β − v). From p + q ≥ n/2 we get α + β + u + u′ + v′ ≤ p + q. With B and B′ this gives α + β ≤ v. But F3 for R₀ gives β − v ≥ (α + u′)/2, so α + β ≥ v + u′/2. And u′ is large: v′ ≥ p − u′ and v′ ≤ 2u′ give u′ ≥ p/3. Contradiction.

*All nine cases, with the errors.* They are linear programs ([`room_lp.py`](room_lp.py)): the lengths above, F3 for all eleven pieces, the first and last letter (at most 2 nodes per side), and errors 0 ≤ e₁, e₂ ≤ 50 in b(M y) = q + e₁ and a(y′ M′) = p + e₂ (true values: at most 40). The program looks for the largest C at which both readings can lack room while all four distances are at least C:

| | A′ | B′ | D′ |
|---|---|---|---|
| **A** | 11 | 78 | 119 |
| **B** | 78 | 15 | 115 |
| **D** | 119 | 115 | 156 |

So from 157 on one reading has room. The other steps ask for more; 1,000 is enough for all of them. ∎

## 6. The last heavy window near the end

*What is left:* reading 1 (or 2) has the last heavy window W = I … J₁ with a rest R after it of at most 145 nodes. Then a(W) = p + 1 or p + 2, and b(W) = q + 1 or q + 2, because dropping the first letter makes it light (or, by C1, ends the word). All other sizes are large.

[`nearend.cpp`](nearend.cpp) goes through every size and both counts of R. It reads letters only near the two ends of W, in R, and at the start of the word, and closes a branch when a layout exists:
* the four pieces of §3, also with x of up to three letters;
* two layouts with five pieces;
* the core (a few letters from both ends of the word mixed in one layer).

Pieces of at most 25 nodes are taken from the exact tables; if such a piece holds unread letters of R, the pair must be in the table for *every* way to fill them. Longer pieces come from T; with unread letters of R the pair must be free of parity for every filling, or the piece too long to be parity-type (F4).

*Why the large sizes do not matter.* Four sizes are large: the nodes on each side in the middle of W and in the front of the word. The program allows in a piece with a large stretch only places within 300 of an extreme, and uses 312,516, 387,723, 131,434 and 175,708. No combination of these with coefficients up to 3 is below 5,374. Each place in a layout is such a combination plus a small number. So a place near an extreme is there because the large sizes cancel, and it stays there for all sizes from about 700 on. That is why 1,000 is asked.

*Result* (all sizes with the same final program, about 7 minutes on 4 cores):

| nodes in R | core of at most | start cases | closed branches | open |
|---|---|---|---|---|
| 0 to 13 | 12 nodes | 968 | 38,258 | 0 |
| 14 to 22 | 12 nodes | 1,200 | 78,065 | 0 |
| 23 to 28 | not used | 1,040 | 13,338 | 0 |
| 29 to 60 | not used | 8,800 | 140,933 | 0 |
| 61 to 145 | not used | 49,856 | 844,775 | 0 |

"Closed" means that a layout exists for every word that fits what has been read, or that no word fits.

*Second program.* [`check_near.py`](check_near.py) takes a random sample of closed branches, fills every unread stretch with random real letters (a few hundred, other sizes than above), carries the layout over and tests it from the definitions. One branch in 40, 88,957 in all: 59,149 layouts, none wrong; 24,233 branches called impossible, all confirmed; for 5,575 no filling exists. It does not test that the branches cover all words; that rests on the reading rule (always the three letters 0, 1, 2).

*Two bugs found and repaired on the way.* The four-piece tool read the first letter of the word without asking whether it had been read. And two unread stretches with nothing read between them were taken for one, with wrong sizes; the second program found this one. All numbers above are from runs with both repaired. `zones.cpp` mode S has only one stretch in front, so only the first bug could touch it; its count is the same after the repair.

## 7. The argument followed on words

[`follow.py`](follow.py) does what §2 to §5 say, literally: it looks for the cut, then for the good window in the two readings. Every layout then goes through the independent checker [`check_tri.py`](check_tri.py). Words: mixed from regular and random parts, no regular stretch of 6 letters; half of the pairs chosen where a cut is unlikely.

| words | nodes | distance C | cut | four pieces | near the end (§6) | argument fails |
|---|---|---|---|---|---|---|
| 12 | 14,000 | 2,000 | 400 | 68 | 0 | 0 |
| 200 | 1,200 | 100 | 12,466 | 2,144 | 227 | 0 |
| 500 | 400 | 50 | 17,075 | 1,149 | 1,591 | 0 |
| 800 | 250 | 40 | 16,161 | 96 | 2,949 | 1 (no room in either reading) |

## 8. What this does not cover

* **Pairs between T and the middle:** the smaller distance from an extreme is between 5 and 1,000. With both ends on one side and at least 2 apart the open strip is only 5 to 16 (§2). In samples of 40 to 100 nodes all pairs were met.
* **Words with a regular stretch of 6 letters or more.** There M can be locked (§4), and pieces can be parity-type.
* **The corners:** one place 0 and the other at most 4, from the bottom or from the top. They are outside T as well.
* Lobsters with three or more bare spine nodes in a row, or with larger branches.

**A lead.** Regular stretches of 6 to 9 letters look within reach by the same argument: the window lemma then needs 11 windows instead of 7 (computed, §4), and the end check closed the two sizes finished so far (R of 5 and 12 nodes). Longer sizes are slow and not done.

## 9. How to run

```sh
python3 slide_small.py ; python3 room_lp.py          # needs scipy
python3 follow.py 12 14000 2000 60 1                  # words, nodes, C, pairs per word, seed
g++ -O3 -pthread -o nearend nearend.cpp && S=6 ./nearend TABDIR 13 13 99 12      # RMIN RMAX, most letters read, core size
S=6 SAMPLE=40 ./nearend TABDIR 33 44 99 0 > s.txt       # one closed branch in 40, for check_near.py
```
