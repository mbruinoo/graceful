# Lobsters with both spine ends in the middle (reader B)

**Middle theorem.** *Take a lobster in which every spine node is bare, or has one leaf, or has one leg of 2 nodes, with no three bare spine nodes in a row. Write its spine as a word (0 = bare, 1 = leaf, 2 = leg) and suppose the word contains none of 1 1 1 1 1 1, 2 0 2 0 2 0, 0 2 0 2 0 2. Choose a place for the first spine node and one for the last, each at least 1,000 places from the lowest and from the highest place of its side (two different places, if both ends are on one side). Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) puts the two ends there. No pair is excluded.*

**Part 1 (both ends on one side, much closer to the extremes).** *Take any lobster of this kind, with regular stretches or without. Let both spine ends be on one side, with A nodes, and ask for the places p < q. The pair is met*
* *if q ≥ p + 2, p ≥ 16 and q ≤ A − 17, provided no beginning and no end of the word with at least 25 nodes is parity-type (§1);*
* *if q = p + 1, p ≥ 36 and q ≤ A − 36, provided no part of the word with at least 25 nodes is parity-type.*

*For p > q read the word backwards.*

**Why it matters.** [Statement T](lobster_anyletters_26dec.md) (**Proved**) puts one spine end near an extreme. This theorem covers the pairs with both ends far from the extremes, for every length.

**Verdict: proof complete, my check passes.** Computer-assisted. By hand: §2 to §6, except that a finite list of short words is computed (§1) and six sums of inequalities are added up (§5). By program: the finite table of §7 and the one for q = p + 1 (§2.3). Every computation has at least two separate programs (§8). The status word is for the helm to enter.

**Helm note, 26 Dec 2026.** A further referee read the parts of this file that were new ([`lobster_middle_onB.md`](../../tools/meet/referee/lobster_middle_onB.md)): the hand proof of the window lemma (§4; brute force on all words to 14 letters, 7 is sharp), the hand step of §6 (38 nodes suffice), the six sums of §5 (largest exactly 124) all stand; all 14,592 damaged layouts that passed the check are right layouts; one pointer in §10 was repaired. The theorem is entered as **Proved** (computer-assisted) in README §43.2.

![the four ways a word is taken apart](../../figures/lobster_middle_proof.png)

First writer: [`MIDDLE.md`](../../src/lobster/middle/MIDDLE.md). Referees: [Part 1](../../tools/meet/referee/lobster_middle_cut_A.md), [the rest](../../tools/meet/referee/lobster_middle_A.md) (both: stands with repairs; where they went is in §10). My check: [`check_lobster_middle/`](check_lobster_middle/).

**New in this file:** the window lemma has a proof by hand (§4). With it the end of the word is settled by hand as soon as 38 nodes follow the last heavy window, so the table needs 38 sizes instead of 146.

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter, class K | the spine read from one end; 0 = bare spine node (1 node), 1 = with a leaf (2 nodes), 2 = with a leg of 2 nodes (3 nodes); class K: no 0 0 0 | 2 1 0: 6 nodes |
| side 0, side 1 | the two colour classes; the first spine node of the word is on side 0. The spine nodes change side at every letter | |
| a(x), b(x), \|x\| | nodes of a piece x on side 0, on side 1, and in all; the sides are those of the whole word. A = a(w), B = b(w), n = \|w\| | 2 on side 0: a = 2, b = 1 |
| place, depth | place: position 0, 1, 2, … on the own side; depth: the same counted from the top | on a side of 5 nodes, place 1 has depth 3 |
| α-labelling | the places fill both sides and the n − 1 edge sums (place + place) are 0, …, n − 2, once each. Graceful numbers: the place on side 0, n − 1 − place on side 1 | path a – b – c: a, c on 0, 1 and b on 0 |
| (p, q); met | the first spine node on place p, the last on q; some α-labelling does it | |
| low pair, high pair | two places that exist, different if on one side, the smaller at most 4, and if it is 0 the larger at least 5. High pair: the same for the depths | (0, 5), (2, 3); not (0, 4) |
| regular stretch | a part 1 1 1 … or 2 0 2 0 … or 0 2 0 2 …; *w is irregular*: it has none of 6 letters | |
| parity-type | the word without its first three and last three letters is a regular stretch (or empty) | 0 1 2 1 1 1 1 0 0 1 |
| free | no low and no high pair is excluded for this piece by the count mod 2 of Statement T | |
| stack | pieces of the word, each labelled by itself; one gets the lowest places on both sides, the next the places above, and so on | §3 |
| window, light, heavy, good | §4 | |

## 1. What is used

* **T** (Statement T, **Proved**, [README §43.1](../../README.md), [proof](lobster_anyletters_26dec.md)). *A word of class K with at least 19 nodes that is free has an α-labelling for every low pair and every high pair.*
* **F1** ([same file, §1](lobster_anyletters_26dec.md)). *With at least 19 nodes, a side with a spine end on it has at least 7 places, and every side has at least 6.*
* **F2** ([same file, Lemma 1](lobster_anyletters_26dec.md)). *A word of class K with at least 25 nodes that is not parity-type is free.*
* **F3** (slope). *Every run of neighbouring letters has b ≤ 2a + 1 and a ≤ 2b + 1.* A letter 0, 1, 2 on side 1 adds +1, −1, 0 to b − 2a; on side 0 it adds −2, −1, −3. The sides alternate, so the sum is at most 1. The other half is the same with the sides exchanged.
* **F4** (six letters). *Two neighbouring letters have at most 3 nodes on a side; six have at most 9, seven at most 11.* (A letter has at most 2 nodes on the side of its spine node and at most 1 on the other.)
* **Turning.** A word may be read backwards, and every place may be replaced by its depth (a sum s becomes n − 2 − s).

> **Lemma 1.** *An irregular word of class K with at least 20 nodes is free.*

*Proof.* From 25 nodes on, a word that is not free is a R e with a, e of at most 3 letters and R a regular stretch (F2). R has at most 5 letters, so at most 11 nodes, and the word at most 9 + 11 + 9 = 29. The words of 19 to 29 nodes are gone through by program: exactly one irregular word has an excluded pair, 0 0 1 2 0 2 0 2 1 0 0 with 19 nodes, for (0, 8) and (8, 0). ∎

From §3 on w is irregular; every part of an irregular word is irregular. So **every piece with at least 20 nodes is free**, and parity plays no role any more.

## 2. One cut

> **Cut statement.** *Let w = x y with x and y free, at least 19 nodes each. Let t(x) be the number of nodes of x on the side of the last spine node of w. Put δ = a(x) − 1 − p and ε = q − t(x). If δ ≥ 0 and ε ≥ 0, and it is not the case that one of them is 0 and the other at least 5, then (p, q) is met* (p, q being places that exist).

*Proof.* Give x the lowest places and y the rest. The sums inside x are 0, …, |x| − 2, those inside y are |x|, …, n − 2; the cut edge must take |x| − 1. If the last node of x has depth d in x and the first node of y has place e in y, the cut edge has the sum |x| − 1 − d + e. So e = d is needed, and enough. (This is Kotzig 1973, Lemma 5: **Classical**.)

The first node of x is on p, depth δ in x; the last node of y is on place ε of y. Both exist. We need a d such that the depths (δ, d) are a high pair of x and the places (d, ε) a low pair of y; then T labels both.
* *δ, ε ≥ 1:* take d in 1, …, 4, different from δ and from ε. The smaller entry of each pair is then between 1 and 4.
* *δ = 0 or ε = 0, both at most 4:* take d = 5. It exists by F1, differs from δ and ε, and in each pair the smaller entry is at most 4 and the larger is 5. ∎

### 2.1 Both ends on one side, q ≥ p + 2

*Proof of the first line of Part 1.* Here t = a. For longer and longer beginnings x the number a(x) grows by 0, 1 or 2 per letter, so it takes one of any two neighbouring values.
* *q − p ≤ 5:* it takes a value v in {p + 1, p + 2}. Then δ = v − 1 − p is 0 or 1, and ε = q − v is between 0 and 4.
* *q − p ≥ 6:* it takes a value v in {p + 2, p + 3}. Then δ ≥ 1 and ε ≥ 3.

x has v ≥ 17 nodes on side 0, y has A − v ≥ A − q ≥ 17. By F3 each has at least 8 on side 1, so at least 25 in all, and is free by F2. ∎

### 2.2 q = p + 1, and some beginning x has a(x) = p + 1

The Cut statement applies with δ = ε = 0 (d = 5), already for p ≥ 16 and q ≤ A − 17; the sizes are as in 2.1.

### 2.3 q = p + 1, and the count jumps

Otherwise the count goes from p to p + 2 at a letter 2 whose spine node is on side 0. Cut w = u M₁ M₂ v, with u and v very short. Stack: M₁ lowest, then **u and v together in one layer** (the *core*), then M₂. In the core of c nodes the c − 2 edges take all sums from 0 to c − 2 but one, say m.

Let r be the place of the last node of u in the core, r′ that of the first node of v. Ask from M₁ for its two ends at the depths d₁, d₂ (a high pair), from M₂ for the places e, f (a low pair). Let s be the side of the last node of M₁, s̄ the other one, s′ the side of the last node of M₂, and c_z the nodes of the core on side z. Counted from |M₁| − 1, the three cut edges have the sums

r − d₁,  c_s̄ + e − d₂,  1 + c_s′ + f + r′,  and the free sums are 0, m + 1, c.

So the layout is right when these are the same three numbers, and when in the core the first node of w is on i and the last on i + 1, with a(M₁) + i = p.

*By program.* The table [`jump.txt`](check_lobster_middle/jump.txt) is a tree of readings: it reads a next letter at the beginning of the word, at its end, before the jump, or after it, always with the three branches 0, 1, 2, and drops a branch only for 0 0 0. **At each of its 3,463 ends it names a layout, with the whole labelling of the core.** At most 13 letters are read, the core has at most 12 nodes, and all depths and places asked from M₁ and M₂ are at most 5, so the sizes of M₁ and M₂ never enter. For all p ≥ 36 and q ≤ A − 36 the letters read do not overlap. M₁ and M₂ have at least p − 4 ≥ 32 and A − p − 6 ≥ 31 nodes on side 0, so by F3 more than 25 in all; they are free by the condition of Part 1. ∎

**Same side in the Middle theorem.** For an irregular w and places at least 1,000 from the extremes, all pieces above have more than 29 nodes, so they are free by Lemma 1. Part 1 settles all these pairs. **From here on w is irregular and its ends are on opposite sides:** p counts on side 0, q on side 1, and t = b.

## 3. Four pieces

> **Four-piece statement.** *Let w = x N M y with x the first letter. Suppose*
> 1. *N, M and y have at least 20 nodes each;*
> 2. *a(M) = p, and q₁ = q − b(M) − b(x) satisfies 0 ≤ q₁ < b(y); if q₁ = 0, then x is a letter 1 or 2;*
> 3. *a(M) ≥ b(y) + b(x) + 1 and b(M) ≥ a(y) + a(x) + 1;*
> 4. *b(N) ≥ a(y) + a(x).*
>
> *Then (p, q) is met.*

*Proof.* Stack M, x, y, N, from the lowest places up. The free sums are |M| − 1, |M| + |x| − 1 and |M| + |x| + |y| − 1. Label x by itself with its spine node on 0 (a leaf on 0; a leg on 0 and 1). The first node of w is then on a(M) = p.

*The links.* Let N have its first node on place g and its last on place 0. Let the first and last nodes of M have the depths d₁, d₂ in M. Let y have its first node on h and its last on q₁; this puts the last node of w on b(M) + b(x) + q₁ = q. Let s be the side of the last node of N and v the side of the last node of M; write z_s for the nodes of a piece z on side s.
* x to N has the sum |M| + b(x) + b(y) + g. It is the third free sum exactly when g = a(y) + a(x) − 1.
* N to M has the sum |M| − 1 + x_s + y_s − d₁. It is the first exactly when d₁ = x_s + y_s.
* M to y has the sum |M| − 1 − d₂ + h + (nodes of x not on side v). It is the second exactly when h = d₂ + x_v.

*The choice.* If q₁ ≥ 1: h is 2 or 3, different from q₁, and d₂ = h − x_v. If q₁ = 0: h = 5 and d₂ = 5 − x_v. As x_v ≤ 2, and x_v ≥ 1 if q₁ = 0 (a letter 1 or 2 has nodes on both sides), 0 ≤ d₂ ≤ 4.

*The pieces.* All are free (Lemma 1).
* **N**, places (g, 0): g ≥ 1 + 6 − 1 = 6 by F1, and g ≤ b(N) − 1 by 4. Low pair.
* **M**, depths (d₁, d₂): d₁ ≥ 6 by F1, it exists by 3 (one half for each value of s), and d₂ ≤ 4. High pair.
* **y**, places (h, q₁): for q₁ ≥ 1 both are at least 1, h ≤ 3 and h ≠ q₁. For q₁ = 0, h = 5. h exists by F1, q₁ by 2. Low pair. ∎

![one lobster in four pieces, stacked](../../figures/lobster_middle_stack.png)

## 4. Good windows

Let p, q ≥ 1,000. For a letter i the **window** W_i is the shortest run of letters starting with i that has more than p nodes on side 0; near the end of the word there is none. So a(W_i) is p + 1 or p + 2. It is **light** if it has at most q nodes on side 1, else **heavy**. A letter i is **good** if some run M starting with i has a(M) = p and b(M) ≤ q − 1.

> **Lemma 2.** *Among 7 neighbouring light windows one belongs to a good letter, and there M is the window without its last letter or its last two letters.*

*Proof.* **(a) How a light window can fail.** Let ℓ be the last letter of W_i, and call i *bad* if ℓ cannot be dropped, nor ℓ and the letter before it, to leave such an M.
* *ℓ stands on side 1.* On side 0 it has at most 1 node, so exactly 1; it is a 1 or a 2 and has a node on side 1 too. Without it: p on side 0, at most q − 1 on side 1. Good.
* *ℓ on side 0, a(W_i) = p + 2.* Then ℓ = 2, and without it p and at most q − 1 are left. Good.
* *ℓ on side 0, a(W_i) = p + 1, ℓ = 1.* Good in the same way.
* *ℓ on side 0, a(W_i) = p + 1, ℓ = 0.* Without it p on side 0 are left. Good, unless b(W_i) = q; and if the letter before ℓ is a 0, it can be dropped too (it stands on side 1), which makes b = q − 1: good again.

So if i is bad, ℓ stands on side 0 and a(W_i) = p + 1, and ℓ is a 2, or ℓ is a 0 and the letter before it is not a 0.

**(b) What stands at a bad letter.** *Let i be bad and let W_{i+1} be a light window. If the letter i has exactly one node on side 0, then i + 1 is good.* Take the letter i away from W_i: exactly p nodes on side 0 are left, and the next letter g after W_i stands on side 1. If g is 1 or 2, W_{i+1} ends with g, on side 1: good by (a). If g = 0, the window ends with the next letter h, on side 0. If h = 2, it has p + 2 nodes on side 0; if h = 1 or h = 0, it has p + 1, and for h = 0 the letter before it is g = 0. Good by (a) each time.

**(c)** A letter without exactly one node on side 0 is a 2 on side 0 or a 0 on side 1. So if seven neighbouring light windows were all bad, the first six of their letters would be 2 0 2 0 2 0 or 0 2 0 2 0 2: a regular stretch of 6 letters. ∎

*A remark.* The same proof shows: if no part 2 0 2 0 … or 0 2 0 2 … of the word has more than r letters, then one of r + 2 neighbouring light windows is good. Two programs found 7 (r = 5) and 11 (r = 9) before; they agree.

## 5. Two readings, and why one of them has room

Count places from the bottom or from the top, whichever makes p + q ≥ n/2 − 1 (the two sums add up to n − 2). Suppose the Cut statement settles (p, q) neither for w nor for w read backwards. Then:

* **C0.** *The first window W₁ is heavy.*
* **C1.** *An end z of the word with a(z) ≤ p has b(z) ≤ q.*

*Proof.* Let x = W₁ and suppose b(x) ≤ q. Then δ = a(x) − 1 − p is 0 or 1 and ε = q − b(x) ≥ 0. The Cut statement applies unless δ = 0 and ε ≥ 5. In that case add letters to x until a(x) ≥ p + 2. Two letters are enough; a second one is needed only if the first is a 0 on side 1. So b grows by at most 2, ε ≥ 3 and δ ≥ 1, and it applies. (x and y have more than 900 nodes.) C1 is C0 for the word read backwards: there the shortest end z with b(z) ≥ q + 1 has a(z) ≥ p + 1. ∎

**Reading 1.** Write w_i for the end of the word from the letter i on. Look at the letters i ≥ 2 such that b(w_i) ≥ q + 30, the window W_i exists, and at least 30 nodes follow it. The letter 2 is one: b(w_2) ≥ B − 1 ≥ q + 1000, a(w_2) ≥ A − 2 ≥ p + 999, and at least 997 nodes on side 0 follow W_2. When i grows, each condition stays false once it is false. **Let i\* be the last such letter.** One of two things stops at i\* + 1:
* **(S1)** b(w_{i\*+1}) ≤ q + 29, so b(w_{i\*}) ≤ q + 31; or
* **(S2)** no window, or at most 29 nodes after it. These have at most 19 on side 0 (F3), so a(w_{i\*}) ≤ (p + 2) + 19 + 2 = p + 23.

So at least min(B − q − 31, A − p − 23) ≥ 970 nodes of one side come before i\*, at least 485 letters. Hence the seven windows from i\* − 6 to i\* exist. If one of them is heavy, go to §6. **If all are light,** take a good letter i among them (Lemma 2), with its M, and let y be the rest after M and N the letters 2, …, i − 1.

*Conditions 1 and 2 of §3 hold.* N has at least 470 letters, M at least 1,000 nodes, y at least 30. b(M) ≤ q − 1 gives q₁ ≥ 1 − b(x) ≥ 0. If q₁ = 0 then b(x) = 1, so x is 1 or 2. And b(M) + b(y) = b(w_i) ≥ q + 30 gives q₁ < b(y).

*What can fail is conditions 3 and 4: **room**.*
* *If (S2) stopped i\*:* a(w_i) ≤ p + 32 (F4), so a(y) ≤ 32 and b(y) ≤ 65. There is room: p ≥ 1000 ≥ 65 + 2; b(M) ≥ (p − 1)/2 ≥ 499 ≥ 32 + 3; a(N) ≥ 1001 − 32 − 2 = 967, so b(N) ≥ 483 ≥ 34.
* *If (S1) stopped it:* **b(M y) = b(w_i) = q + e₁ with 30 ≤ e₁ ≤ 40** (F4).

**Reading 2** is reading 1 for the word read backwards; it has q in the place of p, and the same p + q. In the terms of w it takes a beginning y′, then M′ with b(M′) = q, then N′, and the last letter z; and if (S1) stopped it, a(y′ M′) = p + e₂ with 30 ≤ e₂ ≤ 40.

> **Room lemma.** *If all four distances (p and q from both extremes) are at least 125, it is impossible that both readings end in all light windows, both by (S1), and both without room.*

*Proof.* Let C be the smallest of the four distances: p, q ≥ C, A − 1 − p ≥ C, B − 1 − q ≥ C.

*The two readings overlap.* |M y| + |y′ M′| = 2p + 2q + e₁ + e₂ + a(y) + b(y′) ≥ n − 2 + 60 > n.

*y′ ends before M begins.* Otherwise B = b(x N) + b(M y) ≤ b(y′) + q + e₁. So at most e₁ ≤ 40 nodes on side 1 follow y′ M′, and by F3 at most 81 on side 0. But A − p − e₂ ≥ 126 − 40 = 86 follow it. *In the same way M′ ends before y begins:* otherwise at most 40 nodes on side 0, so at most 81 on side 1, stand before M y, and there are B − q − e₁ ≥ 86.

So w = y′ N₀ O R₀ y with M′ = N₀ O and M = O R₀. The first letter x lies in y′, the last letter z in y; a(x) ≤ 2, b(x) ≤ 1, b(z) ≤ 2, a(z) ≤ 1. No room means one of A, B, D and one of A′, B′, D′:

| reading 1 | reading 2 |
|---|---|
| **A**: p ≤ b(y) + 1 | **A′**: q ≤ a(y′) + 1 |
| **B**: b(O R₀) ≤ a(y) + 2 | **B′**: a(N₀ O) ≤ b(y′) + 2 |
| **D**: b(y′ N₀) ≤ a(y) + 2 | **D′**: a(R₀ y) ≤ b(y′) + 2 |

(D: b(N) ≤ a(y) + a(x) − 1 and b(N) = b(y′ N₀) − b(x). For x = 0 the right side is even smaller.)

What is known: a(O R₀) = p, b(O R₀ y) = q + e₁, b(N₀ O) = q, a(y′ N₀ O) = p + e₂, 0 ≤ e₁, e₂ ≤ 40, n ≤ 2p + 2q + 2, the four distances, and F3 for all 15 runs of neighbouring pieces among y′, N₀, O, R₀, y. *Each of the nine cases is one addition of such inequalities, with fixed multipliers.* The multipliers are in [`room.txt`](check_lobster_middle/room.txt), one line for each of six cases (the other three follow by reading backwards); adding them up is all the check does. What comes out:

| C is at most | A′ | B′ | D′ |
|---|---|---|---|
| **A** | 6 | 61⅓ | 93 |
| **B** | 61⅓ | 14 | 91 10⁄13 |
| **D** | 93 | 91 10⁄13 | 124 |

So C ≤ 124. ∎

*The reason behind the table, for B and B′ with all small errors left out.* Let N₀ = (α, β), y = (u, v), y′ = (u′, v′), as (side 0, side 1). Then R₀ = (α + u′, β − v). From p + q ≥ n/2 one gets α + β + u + u′ + v′ ≤ p + q; B and B′ say u ≥ q − v and v′ ≥ p − u′. Together α + β ≤ v. But F3 for R₀ gives β − v ≥ (α + u′)/2. So u′ and α are about 0, and then v′ ≥ p is large while u′ is not: against F3.

**So far:** if neither the Cut statement nor the Four-piece statement gives (p, q), then in one of the two readings one of the seven windows is heavy. We may read the word in that direction.

## 6. The last heavy window, with 38 or more nodes after it

Let W = W_I be the **last heavy window of the word**, F the letters before it and R those after it. So I ≥ i\* − 6.

*Sizes.* If (S1) stopped i\*, then b(w_I) ≤ q + 40 by F4, and b(W) ≥ q + 1: so b(R) ≤ 39 and a(R) ≤ 79. If (S2) did, a(w_I) ≤ p + 32 and a(W) ≥ p + 1: so a(R) ≤ 31 and b(R) ≤ 63. In both cases |R| ≤ 118.

*b(W) is q + 1 or q + 2, and the first letter of W has at least b(W) − q nodes on side 1.* Take the first letter away. If W_{I+1} exists, it is light and contains what is left of W (without its last letter, W has at most p nodes on side 0). If it does not exist, the end w_{I+1} has at most p nodes on side 0, and C1 applies. Either way what is left has at most q nodes on side 1.

Therefore b(F) ≥ 1001 − 2 − b(R) ≥ 936 and a(F) ≥ 1001 − 2 − a(R) ≥ 920.

**Let |R| ≥ 38.** Then a(R), b(R) ≥ 13 by F3.
* *The seven windows after I exist and are light:* a(w_{I+7}) ≥ (p + 1) + 13 − 11 > p by F4. They come after the last heavy one.
* Take a good letter i = I + k among them, 1 ≤ k ≤ 7 (Lemma 2), with its M; y is the rest after M, and N the letters 2, …, i − 1.
* *Condition 1.* N and M are long. At most 7 letters, so at most 21 nodes, are left out: |M| + |y| ≥ (p + 1) + (q + 1) + 38 − 21, and |M| ≤ p + q − 1. So |y| ≥ 20.
* *Condition 2.* As in §5, q₁ ≥ 0, and x is 1 or 2 if q₁ = 0. And b(M) + b(y) ≥ (q + 1) + 13 − 11 > q gives q₁ < b(y).
* *Conditions 3 and 4.* W_i does not end before W, and M is W_i without at most two letters. So y lies in R and the two letters before it: a(y) ≤ a(R) + 3 ≤ 82 and b(y) ≤ b(R) + 3 ≤ 66. There is room: p ≥ 1000 ≥ 66 + 2; b(M) ≥ 499 ≥ 82 + 3; b(N) ≥ b(F) − 1 ≥ 935 ≥ 82 + 2.

The Four-piece statement gives (p, q). ∎

## 7. The last heavy window, with at most 37 nodes after it

> **End statement.** *Let w = F W R be an irregular word of class K with ends on opposite sides, and let p, q ≥ 700 be such that*
> 1. *a(W) = p + da and b(W) = q + db with da, db in {1, 2}; the last letter of W has at least da nodes on side 0, the first at least db on side 1;*
> 2. *(W is the last heavy window, and C1) every run that starts after the first letter of W and has at most p nodes on side 0 without its last letter has at most q on side 1;*
> 3. *a(F), b(F) ≥ 700 and |R| ≤ 37.*
>
> *Then (p, q) is met.*

By §6 all this holds here: such a run in 2 lies in a later window, which is light, or in an end with at most p nodes on side 0.

*Proof, by program.* A **start case** is a pair (a(R), b(R)), da, db, and the sides of the first and last letter of W. For each one there is a tree of readings. It reads letters at six spots: after the beginning of w, before W, after the beginning of W, before the end of W, after the beginning of R, before the end of w. **At each step it splits into the three letters 0, 1, 2, always.** Each end of the tree is one of two things.

* **"No such word".** The letters read contain 0 0 0 or a regular stretch of 6; or no letters fill what is unread of R with the right number of nodes on each side; or 1 or 2 is broken.
* **A layout.** The word is cut into 2 to 5 pieces, cuts being made only next to letters that have been read. The pieces are stacked in a given order, each in its own layer, or with the first and last piece together in one layer (a core as in §2.3, here of at most 12 nodes). For each cut the table says which free sum it takes, and one of the two places at the cut.

*The sizes are unknowns.* Every number of nodes and every place is a formula: a whole-number combination of a(F), b(F), p and q, plus a constant. A bound counts only if it follows from a(F), b(F), p, q ≥ 700 alone, with no upper limit. So one layout serves all long words at once.

*What is tested for a layout:*
* the pieces follow each other and fill the word; the first node of w is on p, the last on q;
* the cut edges take exactly the free sums, each once, as equal formulas;
* a piece of at most 18 nodes has been read completely, and the pair asked from it has a labelling in the table, given with all its places and tested from the definition; the same for each core;
* from every other piece a low or a high pair is asked, with places that exist. It has at least 20 nodes, or it has 19 and is not the one word of Lemma 1 (if some of its letters are unread, those that are read rule this word out). Then T gives the labelling.

*Result.* All 38 sizes of R: **1,650 start cases in which a word exists, 408,706 layouts, all right, 0 open**; 461,708 readings without a word; at most 28 letters read, so the letters read never overlap. The table uses 26,032 labellings of small pieces and 6,706 cores. ∎

**End of the proof of the Middle theorem.** Same side: §2. Opposite sides: the Cut statement, or C0 and C1 hold; then in one reading §5 finds four pieces with room, or a heavy window is among the seven, and §6 or §7 applies. ∎

**Nothing is excluded.** An excluded pair would be impossible (T, §2 there), and all pairs of the theorem are met. The reason is Lemma 1: an irregular word of at least 20 nodes is out of reach of the count mod 2.

## 8. What is computed, and by whom

| Fact | Writer ([`middle/`](../../src/lobster/middle/)) | Referees | Reader B ([`check_lobster_middle/`](check_lobster_middle/)) |
|---|---|---|---|
| Lemma 1: one irregular word with an excluded pair | – | `facts.cpp`, second referee: 259 words, one irregular, 19 nodes | `check`: 777,172 + 191 words |
| q = p + 1 at a jump, from 36 | `zones.cpp`, for places from about 700 on | `jumpA.cpp`, first referee: 3,463 branches, 0 open | `check` with `jump.txt`: 3,463 layouts |
| window lemma (by hand here) | `slide_small.py`: 296 states, 7 windows | `windowA.cpp`, second referee: the same | by hand |
| room lemma | `room_lp.py`: 156 | `roomA.py`, second referee, exact fractions: 156 | `check` with `room.txt`: 124 |
| last heavy window, R of 0 to 37 nodes | `nearend.cpp`; `check_near.py` on a sample | `endA.cpp`, second referee: 0 open | `check`: 408,706 layouts |
| the same, R of 38 to 145 nodes | `nearend.cpp` | `endA.cpp` | by hand (§6) |

*No computation that the proof needs is covered by one program only.* Two remarks on what "two" means:
* For p from 36 to about 700 the jump case rests on `jumpA` and my `check`, not on the writer's program.
* The room values differ because the assumptions do: the writer and the referee allow errors up to 50 and 2 nodes per side for x and z; I use 40 and the true numbers. All are far below 1,000.

The writer's programs were not run by the second referee, nor by me: `nearend.cpp`, `check_near.py`, `zones.cpp`, `follow.py`, `room_lp.py`. The proof does not depend on them.

**How my check works.** [`check.cpp`](check_lobster_middle/check.cpp) searches for no labelling and no layout. It reads the tables and tests every line; it expands the trees by itself, so a missing branch, or a branch wrongly called impossible, is noticed. It takes about 5 seconds. The tables were made by [`make_end.cpp`](check_lobster_middle/make_end.cpp) and [`make_jump.cpp`](check_lobster_middle/make_jump.cpp), which borrow the referees' searches; nothing they write is believed untested. `check.cpp` shares no code with the referees' or the writer's programs.

**Tests** (no step rests on them). [`build.cpp`](check_lobster_middle/build.cpp) follows this file literally on long words: the cut, the readings, the good letter, the last heavy window, the trees with the real letters of the word. It takes the pieces apart with the blocks and labellings of [Statement T's check](check_lobster_anyletters/), writes the whole labelling down, and tests it from the definition with graceful numbers. Words: random, periodic, regular parts broken by a letter, two halves of opposite slope. Many pairs are made to fit a window.

| nodes | distance C | labellings built and right | of these: four pieces, last window by table, last window by hand, jump | places exactly at C | wrong, argument fails, piece not built |
|---|---|---|---|---|---|
| 2,147 to 2,257 (ends on one side, Part 1) | 1,000 from one extreme, at least 40 from the other | 2,661 | 0, 0, 0, 193 | 1,137 | 0, 0, 0 |
| 2,747 to 2,886 | 1,000 from one extreme, at least 250 from the others | 3,655 | 178, 94, 10, 66 | 2,502 | 0, 0, 0 |
| 3,822 to 3,870 (ends on one side) | 1,000 | 205 | 0, 0, 0, 29 | 122 | 0, 0, 0 |
| 4,101 to 4,303 | 1,000 | 2,291 | 100, 81, 5, 104 | 1,686 | 0, 0, 0 |
| 4,299 to 4,513 | 1,000 | 3,501 | 67, 110, 12, 86 | 2,616 | 0, 0, 0 |
| 5,697 to 5,978 | 1,000 | 2,226 | 72, 91, 5, 72 | 1,685 | 0, 0, 0 |
| 537 to 568 | 125 (§9) | 51,371 | 913, 2,073, 370, 1,245 | 41,440 | 0, 0, 0 |
| 997 to 1,051 | 125 (§9) | 18,181 | 233, 684, 93, 431 | 13,818 | 0, 0, 0 |

The other labellings use one cut. Words below about 3,000 nodes have no pair at all at 1,000 from every extreme (a side would need 2,001 nodes), so the first two rows ask for 1,000 from one extreme only.

| Does the check notice errors? | Result |
|---|---|
| one digit changed in half of the layouts of the end table | 204,162 damaged, 189,570 refused; the others pass every test, so they are other right layouts (a place moved by one may still give a pair of T) |
| one labelling of a small piece left out; one line of a tree left out | reported as not complete, both |

## 9. Remarks (not part of the theorem)

**125 instead of 1,000.** Status: **Conjecture** (argued here by one writer, not refereed). The second referee had 250. The places where 1,000 is used, with 125 in its stead:
* *§5, seven windows:* at least min(126 − 31, 126 − 23) = 95 nodes of one side come before i\*, so at least 48 letters.
* *§5, (S2):* p ≥ 67; b(M) ≥ 62 ≥ 35; a(N) ≥ 126 − 34 = 92, so b(N) ≥ 46 ≥ 34.
* *§5, room lemma:* stated for 125 already.
* *§6:* p ≥ 68. M contains W without at most 7 letters in front and 2 at the end, so b(M) ≥ q + 1 − 11 − 3 ≥ 112 ≥ 85. For (S1) b(F) ≥ 126 − 2 − 39 = 85, so b(N) ≥ 84 = 82 + 2; for (S2) b(N) ≥ 126 − 2 − 63 − 1 = 60 ≥ 34 + 2.
* *§7:* now p, q ≥ 125 and a(F), b(F) ≥ 126 − 2 − 25 = 99 (R has at most 37 nodes, so at most 25 on a side). The same table passes with the bounds 124 and 98 (`BIG=124 BIGF=98`).

**q = p + 1 from 21 on.** In the table of §2.3 the long pieces keep at least p − 4 and A − p − 6 nodes on side 0, and 17 are enough. So p ≥ 21 and q ≤ A − 22 seem to be enough. Same status.

**Longer regular stretches.** Lemma 2 has a form for them (§4). Lemma 1 has not: from 6 letters on a piece can be parity-type, and then T can exclude pairs. That is where new work starts.

## 10. The repairs of the referees, and where they are

*First referee (Part 1).*
1. Range for q = p + 1: in the statement (36), derived in §2.3.
2. Parity for q = p + 1, also for pieces inside the word: in the statement, used in §2.3.
3. Why the sizes do not matter: §2.3, all places asked from M₁ and M₂ are at most 5.
4. Parity-type includes 0 2 0 2 …: §0.
5. Range for p > q: Part 1 is stated for p < q and read backwards.
6. The places exist: §0 (low pair), §2.

*Second referee (the rest).*
1. "W is the last heavy window" and C1 are hypotheses of the end check: End statement, 2.
2. Large sizes as unknowns: §7. The paragraph on four stand-in numbers is gone.
3. Numbers in the overlap argument: §5, 86 against 81.
4. Numbers for "M and N are long", and why seven windows exist: §5.
5. The hand proof of the window lemma treated one of two ways to fail: §4 treats all and replaces the program.
6. Two different places if both ends are on one side; the source for q = p + 1 at a jump: in the statement, and in the table of §8.

## 11. Not checked

* Statement T with its Lemma 1 and the sizes of the sides (F1, F2) are taken as **Proved**.
* The new parts, §4 (Lemma 2 by hand), §6 (38 nodes and more by hand) and the multipliers of §5, have been read by me only. The programs of the writer and of the second referee cover the same facts in another way.
* I did not run the writer's programs. Of the referees' I ran `endA` for R of 30 to 37 nodes (34,990 branches, 0 open) and used the search parts of `endA` and `jumpA` to make the tables.
* No new literature search; [`literature_inner_25dec.md`](../literature_inner_25dec.md) §1–13 found no such statement. No claim of novelty beyond it. Not in Lean.
* Not covered: words with a regular stretch of 6 letters or more and ends on opposite sides; pairs between T and this theorem; the corners (one place 0, the other at most 4).

## 12. Commands

```sh
export SCRATCH_URL=…                                             # address of the scratch store
sh notes/proofs/check_lobster_middle/run.sh DIR                  # fetches the end tables, runs check: a few seconds
MAKE=1 sh notes/proofs/check_lobster_middle/run.sh DIR           # makes the end tables anew: about 5 minutes on 4 cores
TESTS=1 sh notes/proofs/check_lobster_middle/run.sh DIR          # the tests of §8 and the remark on 125: about 2 minutes more
python3 src/figs/lobster_middle_proof.py                         # the first picture
```

`jump.txt` and `room.txt` are in the folder. The end tables (`lobster/lob_middle_B_end.tgz`, 1 MB) are in the scratch store.
