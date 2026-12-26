# The middle of a lobster, from 23 places on (reader B)

**Theorem (23 places).** *Take an irregular word (§0: spine nodes bare, or with one leaf, or with one leg of 2 nodes; no three bare ones in a row; no regular stretch of 6). Choose a place for the first spine node and one for the last, two different places if both are on one side. Let each be at least **23** places from the lowest and from the highest place of its side; if both ends are on one side, **17** places are enough. Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) puts the two spine ends there. No pair is excluded.*

**Corollary (32 places; M32).** *The same with 32 in place of 23 and 17.* It is contained in the theorem.

**Why it matters.** The [Middle theorem](lobster_middle_26dec.md) (**Proved**) asks for 1,000 places, [Statement T](lobster_anyletters_26dec.md) (**Proved**) covers the places 0 to 4. The strip between them shrinks from 995 places to 18: the places 5 to 22 (5 to 16 if both ends are on one side).

**How.** By the stacks and windows of the Middle theorem, with a simpler stopping rule (§4). It makes the first writer's two large end tables (3,213,940 layouts, for 32) unnecessary: 16,926 layouts of one simple kind and a list of labelled end pieces are enough.

**Verdict: proof complete, my check passes at 23 and at 17.** Computer-assisted; §7 says which parts are machine-only. A [referee](../../tools/meet/referee/lobster_middle_low_onB.md) worked through all of it with programs of their own and found that it stands at 23, 17 and 32, with one citation to mend; that and their wording points are mended here (§9). The status word is for the helm to enter, in README §43.2.

![what is settled, and the stack used near the end of the word](../../figures/lobster_middle_low_B.png)

First writer: [`lobster_middle_low.md`](lobster_middle_low.md). Referee A on that text: [report](../../tools/meet/referee/lobster_middle_low_A.md). Referee on this file: [report](../../tools/meet/referee/lobster_middle_low_onB.md). My check: [`check_lobster_middle_low/`](check_lobster_middle_low/).

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter | the spine read from one end: 0 = bare spine node (1 node), 1 = with a leaf (2 nodes), 2 = with a leg of 2 nodes (3 nodes); never 0 0 0 | 2 1 0: 6 nodes |
| irregular | none of 1 1 1 1 1 1, 2 0 2 0 2 0, 0 2 0 2 0 2 in it | |
| side 0, side 1 | the two colour classes; the first spine node of the word is on side 0; the spine nodes change side at every letter | |
| a(x), b(x), \|x\| | nodes of a piece x on side 0, on side 1, in all; sides are those of the whole word. A = a(w), B = b(w), n = A + B | 2 on side 0: a = 2, b = 1 |
| place, depth | position 0, 1, 2, … on the own side; depth: the same from the top | on a side of 5 nodes, place 1 has depth 3 |
| α-labelling | the places fill both sides, and the n − 1 edge sums (place + place) are 0, …, n − 2, once each | path a – b – c: a, c on 0, 1, b on 0 |
| (p, q) met | some α-labelling has the first spine node on p and the last on q | |
| low pair, high pair | two places that exist, different if on one side, the smaller at most 4, and if it is 0 the larger at least 5; high pair: the same for depths | (0, 5), (2, 3); not (0, 4) |
| free | Statement T excludes no low and no high pair for this piece | |
| C | the least of the four distances: p, q ≥ C, A − 1 − p ≥ C, B − 1 − q ≥ C. Below, **C ≥ 23** | |
| w_i | the word from the letter i on | w = 2 1 0 1: w_3 = 0 1 |
| window W_i | the shortest run of letters from i on with more than p nodes on side 0. So a(W_i) is p + 1 or p + 2 | |
| light, heavy | W_i has at most q, or more than q, nodes on side 1 | |
| good | some run M from the letter i on has a(M) = p and b(M) ≤ q − 1; otherwise *bad* | |
| stack, core | pieces on layers of places, one layer above the other; a core is a layer shared by the beginning and the end of the word | §3 |

## 1. What is used

* **T** ([Statement T](lobster_anyletters_26dec.md), **Proved**). *A word with at least 19 nodes that is free has an α-labelling for every low pair and every high pair.*
* **F1** ([there, §1](lobster_anyletters_26dec.md)). *With at least 19 nodes, a side with a spine end on it has at least 7 places, every side at least 6.*
* **F3** (slope). *Every run of neighbouring letters has b ≤ 2a + 1 and a ≤ 2b + 1.* A letter 0, 1, 2 on side 1 adds +1, −1, 0 to b − 2a; on side 0 it adds −2, −1, −3. The sides alternate, so the sum is at most 1. The other half is the same with the sides exchanged. *Two small additions:* a run that ends on side 0 has b ≤ 2a. A run that starts and ends on side 1 has a ≤ 2b − 1 (it adds at most −1 per letter on side 1 and at most +1 per letter on side 0 to a − 2b, and has one letter more on side 1).
* **F4.** *Two neighbouring letters have at most 3 nodes on a side.*
* **Lemma 1** ([Middle theorem, §1](lobster_middle_26dec.md), **Proved**). *Irregular words with at least 20 nodes are free. With 19 nodes the only exception is 0 0 1 2 0 2 0 2 1 0 0, for the pairs (0, 8) and (8, 0).* Every part of an irregular word is irregular.
* **Turning.** A word may be read backwards; every place may be replaced by its depth.

**Cut statement** ([there, §2](lobster_middle_26dec.md), **Proved**). *Let w = x y, both free with at least 19 nodes. Let t(x) be the number of nodes of x on the side of the last spine node of w. Put δ = a(x) − 1 − p, ε = q − t(x). If δ, ε ≥ 0, and not (one of them 0 and the other at least 5), then (p, q) is met.* (Two layers, x below y; the cut edge takes the sum |x| − 1. Kotzig 1973, Lemma 5: **Classical**.)

## 2. Both ends on one side: distance 17

* **q ≥ p + 2.** Cut once, w = x y; here t(x) = a(x). (This is the proof of [Part 1](lobster_middle_26dec.md) of the Middle theorem. Its statement cannot be cited: it asks that no beginning or end with 25 or more nodes is parity-type, and an irregular word can have one, for example 2 2 2 1 1 1 1 1 2 2 2.) For longer and longer beginnings a(x) grows by 0, 1 or 2 per letter, so it takes one of any two neighbouring values.
  * *q − p ≤ 5:* it takes a value v in {p + 1, p + 2}. Then δ is 0 or 1, and ε = q − v is between 0 and 4.
  * *q − p ≥ 6:* it takes a value v in {p + 2, p + 3}. Then δ ≥ 1 and ε ≥ 3.

  x has v ≥ 18 nodes on side 0, y has A − v ≥ A − q ≥ 18. By F3 each has at least 9 on side 1, so at least 27 in all. *Both are parts of an irregular word with at least 20 nodes, so they are free by Lemma 1.* The Cut statement applies.
* **q = p + 1, and a beginning x has a(x) = p + 1:** the Cut statement with δ = ε = 0; x and y have at least 18 nodes on side 0, as before.
* **q = p + 1, and the count jumps** from p to p + 2 at a letter 2 on side 0. Cut w = u M₁ M₂ v. M₁ ends just before that letter 2 (j = 0) or just after it (j = 1); u and v are the first and last few letters. Stack M₁, then the core of u and v, then M₂. The core has c nodes; its c − 2 edges take all sums 0, …, c − 2 but one, m.

  Let u end on place r and v begin on place r′ of the core. Ask M₁ for its ends at depths d₁, d₂, and M₂ for its ends at places e, f. Let s be the side of the last node of M₁ (s = 1 if j = 0, s = 0 if j = 1), s̄ the other one, s′ that of the last node of M₂, and c_z the core nodes on side z. Counted from |M₁| − 1, the three cut edges have the sums r − d₁, c_s̄ + e − d₂, 1 + c_s′ + f + r′. The free sums are 0, m + 1, c. So the layout is right if these are the same three numbers, and in the core the first node is on i = a(u) − 2j and the last on i + 1.

  *Table [`jump.txt`](check_lobster_middle_low/jump.txt).* **Only the first and last letters of the word are read, at most 5 together; nothing near the jump.** It has 130 layouts, 75 different ones (before: 3,463). The core has at most 12 nodes, and all places and depths asked are at most 5. a(M₁) ≥ p − 3 ≥ 14 and a(M₂) ≥ A − p − 6 ≥ 13, so by F3 the pieces have at least 21 and 19 nodes. With 19 the exception of Lemma 1 is not asked (it needs a place 8). ∎

For p > q read backwards. **From here on the ends are on opposite sides:** p counts on side 0, q on side 1. Places are counted from the bottom or from the top, whichever makes p + q ≥ n/2 − 1.

Suppose the Cut statement settles (p, q) neither for w nor for w read backwards. Then:
* **C0.** *W₁ is heavy.*
* **C1.** *An end z of the word with a(z) ≤ p has b(z) ≤ q.*

*Proof.* Let x = W₁ and suppose b(x) ≤ q. Then δ is 0 or 1, and ε ≥ 0. The Cut statement applies unless δ = 0 and ε ≥ 5. Then add letters until a(x) ≥ p + 2: at most two, b grows by at most 2, so ε ≥ 3 and δ ≥ 1, and it applies. The pieces: x has at least p + 1 ≥ 24 nodes on side 0, the rest at least A − p − 3 ≥ 21; by F3 both have more than 20 nodes. C1 is C0 for the word read backwards. ∎

## 3. Two stacks

**Four layers.** *Let w = x N M y, x the first letter, with*
1. *N and M with at least 20 nodes, y with at least 19;*
2. *a(M) = p, and q₁ = q − b(M) − b(x) with 0 ≤ q₁ < b(y); if q₁ = 0, x is 1 or 2;*
3. *a(M) ≥ b(y) + b(x) + 1 and b(M) ≥ a(y) + a(x) + 1;*
4. *b(N) ≥ a(y) + a(x).*

*Then (p, q) is met.*

*Proof.* Stack M, x, y, N from the bottom. The free sums are |M| − 1, |M| + |x| − 1, |M| + |x| + |y| − 1. The spine node of x is on place 0 of its layer, so on p. Let N have its first node on g and its last on n₀, on side s. Let M have its ends at depths d₁, d₂, the last on side v. Let y have its ends on h and q₁; then the last node of w is on q. Write z_s for the nodes of a piece z on side s.
* x to N takes the third free sum if g = a(y) + a(x) − 1.
* N to M takes the first if d₁ = x_s + y_s + n₀.
* M to y takes the second if h = d₂ + x_v.

Take n₀ = 0. If q₁ ≥ 1 let h be 2 or 3, different from q₁; if q₁ = 0 let h = 5. Then d₂ = h − x_v is between 0 and 4 (for q₁ = 0 the letter x has x_v ≥ 1).
* N: (g, 0) with g ≥ 1 + 6 − 1 by F1, and g exists by 4.
* M: depths (d₁, d₂) with d₁ ≥ 6; d₁ exists by 3.
* y: (h, q₁), a low pair. With 19 nodes the exceptional pairs (0, 8), (8, 0) are not asked.

T labels all three. ∎

**Three layers with a core.** Let w = X N M Y with a(M) = p − i₀ and b(M) = q − t, where i₀, t ≥ 0. Stack M, then X and Y together in one layer, then N. The core has c nodes, c_z of them on side z, its first node on i₀ and its last on t; its edges take all sums 0, …, c − 2 but one, m. Let X end on place e of side σ, Y begin on place h; N on places (g, n₀), its last node on side s; M on depths (d₁, d₂). Counted from |M|, the three cut edges have the sums

e + c_σ̄ + g,  c_s + n₀ − 1 − d₁,  h − 1 − d₂,  and the free sums are −1, m, c − 1.

The layout is right when these are the same three numbers, (g, n₀) is a low pair, (d₁, d₂) a high pair, and M and N have at least 20 nodes. *Least sizes:* a(M) ≥ C − i₀, b(M) ≥ C − t, a(N) ≥ C + 1 + i₀ − c₀, b(N) ≥ C + 1 + t − c₁.

## 4. The stopping rule

Let **i\*** be the last letter i with b(w_i) ≥ q + 1. (The first writer asked besides for 19 nodes after W_i; this is dropped.)
* For every i ≤ i\*, b(w_i) ≥ q + 1, so a(w_i) ≥ p + 1 by C1, and the window W_i exists.
* b(w_{i\*+1}) ≤ q, so the letters 1, …, i\* have at least B − q ≥ 24 nodes on side 1. By F4, 15 letters have at most 23: **i\* ≥ 16**.

So the seven letters i\* − 6, …, i\* have windows and are not the first letter.

**Lemma 2** ([Middle theorem, §4](lobster_middle_26dec.md), **Proved**; copied because its parts are used). *Let p ≥ 1. Among 7 neighbouring light windows one belongs to a good letter.*

*(For p = 0 the run M is empty and the claim fails: 0 0 1 0 0 1 0 0 1 0 0 1 with p = 0, q = 1. Here p ≥ 23.)*

*Proof.* **(a)** Let W_i be light with last letter ℓ. If i is bad, then ℓ stands on side 0, a(W_i) = p + 1, and ℓ is a 2, or ℓ is a 0, b(W_i) = q and the letter before ℓ is not a 0. For:
* ℓ on side 1: it has a node on side 0 (else the window would be shorter), so exactly one, and one or two on side 1. Without it: p and at most q − 1. Good.
* ℓ on side 0 and a(W_i) = p + 2, or a(W_i) = p + 1 and ℓ = 1: without ℓ, p and at most q − 1. Good.
* a(W_i) = p + 1, ℓ = 0 on side 0: good if b(W_i) ≤ q − 1. If the letter before is a 0 (on side 1), drop both: p and at most q − 1. Good.

**(b)** *If i is bad, W_{i+1} is light, and the letter i has exactly one node on side 0, then i + 1 is good.* W_i without its first letter has exactly p nodes on side 0; the next letter g is on side 1. If g is 1 or 2, W_{i+1} ends with it: good by (a). If g = 0, W_{i+1} ends with the next letter h, on side 0. For h = 2 it has p + 2 nodes on side 0; for h = 1 or 0 it has p + 1, and for h = 0 the letter before is a 0. Good each time.

**(c)** So if seven neighbouring light windows were all bad, the first six of their letters would each be a 2 on side 0 or a 0 on side 1: a regular stretch of 6. ∎

*In a good letter with a light window, M is W_i without its last one or two letters.* M ends before ℓ. A letter without a node on side 0 is a 0 on side 1, and two neighbours are not both on side 1. So at most one letter can be dropped besides ℓ.

**Let i be the last of the seven letters i\* − 6, …, i\* that is good or has a heavy window.** The letters i + 1, …, i\* are bad with light windows. Write L for the letters i, …, i\*, and **k** for the number of letters 2 on side 0 strictly between i and i\*. Put **e₁ = b(w_i) − q ≥ 1**.

> **Lemma A.** *Strictly between i and i\* the letters are 2 on side 0 and 0 on side 1, in turn, at most five. So k ≤ 3, and e₁ ≤ b(L) ≤ 3 + 2k.*

*Proof.* The first sentence is (b). Each of these letters has one node on side 1. e₁ = b(L) + b(w_{i\*+1}) − q ≤ b(L). The letters i and i\* have at most 2 nodes on side 1 if they stand on side 1, and at most 1 if they stand on side 0.
* *Both on side 1:* 2 0 2 … 2 stands between, 2k − 1 letters. So b(L) ≤ 4 + (2k − 1). For k = 0 they would be one letter: b(L) ≤ 2.
* *One on each side:* 2k letters between, b(L) ≤ 3 + 2k.
* *Both on side 0:* 2k + 1 letters between, b(L) ≤ 2 + 2k + 1. (k = 0 and one letter: b(L) ≤ 1.) ∎

> **Lemma E (what enters the window).** *Let j be one of these letters 2. When the window moves from W_j to W_{j+1}, exactly two letters enter it: 0 2; or 1 0 or 2 0, and then j + 1 = i\* and b(W_{i\*}) = q. At a letter 0 on side 1 nothing enters.*

*Proof.* j and j + 1 are bad with light windows. By (a) both windows have p + 1 nodes on side 0 and end on side 0. So the letters that enter have together 2 nodes on side 0; they begin on side 1 and end on side 0.
* *Two letters g h:* a(g) ≤ 1 and a(h) ≥ 1. So g = 0, h = 2; or g is 1 or 2 and h is 1 or 0. h = 1 makes j + 1 good, by (a).
* *Four letters:* each pair has one node on side 0, so it is 0 0 or 0 1. The last letter 1, or 0 after a 0, makes j + 1 good. Six letters have at least 3 nodes on side 0.

If h = 0, then b(W_{j+1}) = q by (a). If j + 1 < i\*, the letter j + 1 is a 0 on side 1. Take it away: W_{j+2} has the same end, p + 1 nodes on side 0 and q − 1 on side 1. Without h it shows that j + 2 is good, a contradiction. ∎

*So the letters that enter from W_{i+1} to W_{i\*} are 0 2 0 2 …, k times 0 2, or this with the last 0 2 replaced by 1 0 or 2 0.*

## 5. The word near its end: tables

**Heavy window.** Let W_i be heavy; b(W_i) = q + db. The letter i has at least db nodes on side 1 and db ≤ 2, since without it at most q are left (W_{i+1} is light, or i = i\*). The rest R after W_i has b(R) = b(L) + b(w_{i\*+1}) − b(W_i) ≤ 9 − 1 = 8. So there are finitely many endings: da = a(W_i) − p, db, the letters L, the last two letters of W_i, and R.

**There are 774, and R has at most 17 nodes.** For each one the table [`end.txt`](check_lobster_middle_low/end.txt) has a tree of readings: it reads further letters at the beginning of w, before W, after L, or before the end of W, always with all three branches, and ends in a three-layer stack. 2,366 layouts; at most 3 letters are read besides.

**Good letter, y with at most 18 nodes.** Here y is the rest after M. M has p nodes on side 0; t = q − b(M) ≥ 1, and b(M) + b(y) ≥ q + 1 gives t ≤ b(y) − 1. So y and t are enough to know.
* *11 to 18 nodes: a list.* For each of the 29,519 irregular words y with the last letter on side 1, and each q₁ < b(y), the list has a labelling of y with its last node on q₁ and its first on h, where h is 2, 3 or 4 if q₁ ≥ 1, and 2, 3, 4 or 5 if q₁ = 0. (The list labels y, not T, so (h, q₁) need not be a low pair.) There are 251,039 labellings; 671 pairs (y, q₁) are left out. Now take four layers with n₀ = 1: g = a(y) + a(x) − 1 ≥ 4 − 1 + 1, d₁ = x_s + y_s + 1 ≥ 5, d₂ = h − x_v between 0 and 4 (for q₁ = 0 the letter x has x_v ≥ 1). So (g, 1) is a low pair and (d₁, d₂) a high pair.
* *2 to 10 nodes, and the 671 pairs:* 4,474 endings (y, t, side of the first letter of M) with trees as above, 14,560 layouts in three layers.

The sizes needed are there from C = 22 on. X and Y have at most 23 nodes together. The letters read at the beginning of w and before M are fewer than N has; those read in M are fewer than M has: so no two readings meet.

**From here on: i is good and y has at least 19 nodes.** Conditions 1 and 2 of the four layers hold:
* |M| ≥ p ≥ 23. b(N) = B − b(x) − q − e₁ ≥ 23 − 9 = 14, so N has at least 7 nodes on side 0, at least 21 in all.
* q₁ = t − b(x) ≥ 0, and if it is 0, then b(x) = 1. And q₁ ≤ t < b(y).

**If conditions 3 and 4 hold, we are done. If one fails, there is no room**; then one of these holds (b(x) ≤ 1, a(x) ≤ 2, a(x) + b(x) ≤ 3):

**A**: p ≤ b(y) + 1;  **B**: b(M) ≤ a(y) + 2;  **D**: b(x N) ≤ a(y) + 2.

> **Lemma R.** *Without room, only 0 2 enters (Lemma E), and k ≤ 2.*

*Proof.* k = 3 with only 0 2 would be 0 2 0 2 0 2 in the word. So it is enough to find room if the last letters to enter are 1 0 or 2 0. Then k ≥ 1, j = i\* − 1 is a 2 on side 0, i\* stands on side 1, and b(W_{i\*}) = q. Let R be the rest after W_{i\*}, and r = b(R).
* b(w_{i\*}) = q + r ≥ q + 1, and b(w_{i\*+1}) ≤ q. So r is 1 or 2. R starts and ends on side 1: a(R) ≤ 2r − 1.
* Let K be the letters i, …, i\* − 1, with first letter c₀. Then a(K) = a(c₀) + 2k. If c₀ is on side 1: a(c₀) ≤ 1, b(c₀) ≤ 2, b(K) = b(c₀) + 2k − 1, k ≤ 3. If c₀ is on side 0: a(c₀) ≤ 2, b(c₀) ≤ 1, b(K) = b(c₀) + 2k, k ≤ 2. Both times a(K) + b(K) ≤ 14.
* a(y) = a(w_i) − p = a(K) + 1 + a(R) ≤ a(K) + 2r, and e₁ = b(K) + r.
* From the end of M to the end of W_{i+1} there are a(c₀) + 1 nodes on side 0; the run ends on side 0, so it has at most 2a(c₀) + 2 on side 1. After it come k pairs with at most 2 each, then R: b(y) ≤ 2a(c₀) + 2 + 2k + r ≤ 12.

*Condition 3, first half:* b(y) + b(x) + 1 ≤ 14 ≤ p. *Second half:* b(M) = q + e₁ − b(y), so we need a(y) + b(y) + 3 ≤ q + e₁. The left side is at most 3a(c₀) + 4k + 3r + 5, the right side at least 23 + 2k − 1 + r. It is enough that 3a(c₀) + 2k + 2r ≤ 17, and it is at most 3 + 6 + 4 or 6 + 4 + 4. *Condition 4:* b(N) ≥ 23 − b(K) − r, and a(y) + a(x) ≤ a(K) + 2r + 2. It is enough that a(K) + b(K) + 3r ≤ 21, and it is at most 14 + 6. ∎

So without room **y contains k times 0 2, a run with 2k nodes on each side, k ≤ 2, and e₁ ≤ 3 + 2k ≤ 7.**

## 6. One of the two readings has room

Suppose both readings end with a good letter and without room. In the terms of w, reading 2 gives a beginning y′, then M′ with b(M′) = q, then the rest; a(y′ M′) = p + e₂ with 1 ≤ e₂ ≤ 7.

> **Room lemma.** *This is impossible for C ≥ 23.*

*Order of the pieces.*
* |M y| + |y′ M′| = 2p + 2q + e₁ + e₂ + a(y) + b(y′) > n, since 2p + 2q ≥ n − 2. So the two readings overlap.
* y′ ends before M begins. Otherwise B ≤ b(y′) + b(M y), so at most e₁ ≤ 7 nodes on side 1 follow y′ M′, and at most 15 on side 0. But A − p − e₂ ≥ 24 − 7 = 17 follow. In the same way M′ ends before y begins.

So w = y′ N₀ O R₀ y with M′ = N₀ O and M = O R₀. Write (side 0, side 1): y′ = (u′, v′), N₀ = (m, n₀), O = (p − r, q − n₀), R₀ = (r, s), y = (u, v). Then v = e₁ + n₀ − s and u′ = e₂ + r − m.

| reading 1 | reading 2 |
|---|---|
| **A**: p ≤ v + 1 | **A′**: q ≤ u′ + 1 |
| **B**: b(O R₀) ≤ u + 2 | **B′**: a(N₀ O) ≤ v′ + 2 |
| **D**: v′ + n₀ ≤ u + 2 | **D′**: u + r ≤ v′ + 2 |

Known besides: A − p = e₂ + r + u ≥ C + 1; B − q = e₁ + n₀ + v′ ≥ C + 1; p, q ≥ C; and from the choice of bottom or top

(H)  e₁ + e₂ + r + u + n₀ + v′ ≤ p + q + 2.

> **F3 with e.** *If a run Z of neighbouring pieces contains y, then b(Z) + e₁ ≤ 2a(Z) + 5 and a(Z) + e₁ ≤ 2b(Z) + 5. If it contains y′, the same with e₂.*

*Proof.* Z = Z₁ β Z₂, where β is the run of 2k nodes on each side. F3 for Z₁ and Z₂: b(Z) ≤ 2(a(Z) − 2k) + 2 + 2k = 2a(Z) + 2 − 2k. And e₁ ≤ 3 + 2k. For k = 0 use F3 for Z. The rest is the same with sides exchanged or read backwards. ∎

**The worst case, D and D′.** Adding them: n₀ + r ≤ 4. By D′ and F3 with e for y′ N₀ = (e₂ + r, v′ + n₀),

C + 1 ≤ e₂ + r + u ≤ e₂ + v′ + 2 ≤ e₂ + 2 + (2(e₂ + r) + 5 − e₂ − n₀) = 2e₂ + 2r − n₀ + 7.

In the same way C + 1 ≤ 2e₁ + 2n₀ − r + 7. The sum: 2C + 2 ≤ 2(e₁ + e₂) + (n₀ + r) + 14 ≤ 28 + 4 + 14 = 46. So **C ≤ 22**. ∎

**The other cases** are one short sum each. "F3b z" is b(z) ≤ 2a(z) + 1, "F3a z" is a(z) ≤ 2b(z) + 1; "Fe" is F3 with e.

| Case | Sum | Result |
|---|---|---|
| A A′ | (m ≥ 0) + F3a R₀ + 2·H + 2·(A − p ≥ C + 1) + Fe-a y′ + 2·A + 2·A′ | 2C ≤ 12 |
| A B′ | F3b N₀ + F3a R₀ + (u ≥ 0) + H + (p ≥ C) + (e₁ ≤ 7) + Fe-b y′N₀O + 2·A + 2·B′ | C ≤ 22 |
| A D′ | (a(O) ≥ 0) + F3a R₀ + 2·(p ≥ C) + (e₁ ≤ 7) + 2·(e₂ ≤ 7) + 2·Fe-b y′N₀ + Fe-b y + 3·A + 2·D′ | 2C ≤ 44 |
| B B′ | 2·F3b y′N₀ + 2·F3b N₀ + F3b N₀O + F3a OR₀y + 3·F3a R₀ + F3a R₀y + 4·H + (p ≥ C) + (q ≥ C) + 6·B + 6·B′ | 2C ≤ 42 |
| B D′ | F3a OR₀ + 2·F3a R₀ + (b(R₀y) ≥ 0) + H + 3·(q ≥ C) + 3·(e₂ ≤ 7) + 4·Fe-b y′N₀ + 6·B + 5·D′ | 3C ≤ 68 |

B A′, D A′ and D B′ are A B′, A D′ and B D′ read backwards. C is a whole number: C ≤ 22 in all nine cases. ∎ [`room.py`](check_lobster_middle_low/room.py) adds the six sums in whole numbers.

**End of the proof.** One side: §2. Opposite sides: the Cut statement, or C0 and C1 hold for both readings. In each reading i is heavy, or good with y of at most 18 nodes: §5 meets (p, q). Or it is good with y of at least 19 nodes and has room: four layers. By §6 not both readings are without room. ∎

## 7. What is computed, and by whom

| Fact | Made by | Tested by | Independent of both: the [referee's programs](../../tools/meet/referee/work_lobster_middle_low_onB/) |
|---|---|---|---|
| T, Lemma 1 | | cited, **Proved** | |
| q = p + 1 at a jump: 130 layouts | `make_jump.cpp` | `check.cpp`, at 17 | own search, closed at 17 with 54 layouts |
| end pieces of 11 to 18 nodes: 251,039 labellings, 671 pairs left out | `make_small.cpp` | `check.cpp`, at 23 | own search, the same numbers |
| 774 + 4,474 endings: 16,926 layouts | `make_tree.cpp`; list of endings `start_heavy.py`, `start_good.py` | `check.cpp`, at 23; it finds the list of endings by itself, from b(R) ≤ 8 and the seven letters, without Lemma E | own list, own search at 23: the same endings, 16,883 layouts |
| six sums | by hand (D D′) | `room.py` | exact linear programs: no bound above 22 |

**Machine-only at 23 (ends on opposite sides):**
1. the 251,039 labellings of end pieces with 11 to 18 nodes;
2. the 5,248 endings (774 with a heavy window, 4,474 with a good letter), closed by 16,926 layouts.

**Machine-only at 17 (both ends on one side):**

3. the 130 layouts for q = p + 1 at a jump.

Nothing else, apart from what is cited (T and Lemma 1 are computer-assisted themselves). The lists do not depend on the distance; only the sizes of the pieces do, and the check tests them at 23 and 17. By hand: the cuts, Lemmas 2, A, E and R, both stacks, the order of the pieces and the room sums.

`check.cpp` searches nothing. It builds each core and each end piece from its letters, tests places and sums from the definition, and recomputes every size. **Result at 23 and 17, the default: ALL SHOWN**, 20 seconds. The sizes of the tables are large enough from 22 on (opposite sides) and from 17 on (one side). *Control:* with `OPP=21` or `SAME=16` the check refuses.

*Does it notice errors?* One digit changed in each of the 16,926 layouts: all refused. Two unequal places exchanged in 222,221 end pieces: 222,034 refused; the others are other right labellings.

**Whole labellings** (no step rests on them). `build.cpp` follows §4 to §6 on whole words, writes the labelling down, and tests it from the definition with graceful numbers. It also tests the claims of §4 and Lemma R in every reading.

| Words | distance | labellings built and right | of these: first reading without room | wrong, claim fails, not built |
|---|---|---|---|---|
| 96 to 122 nodes | 23 | 38,093 | 374 | 0 |
| 135 to 176 nodes | 32 | 50,256 | 523 | 0 |
| one or more words around every ending of the table, 104 to 163 nodes | 23 | 26,240 | – | 0 |
| 77 to 100 nodes, ends on one side, q = p + 1 | 17 | 30,944 (3,082 at a jump) | – | 0 |

## 8. The two steps no test had met, and the original route

Under the first writer's rule (at least 19 nodes after W_{i\*}) two steps had been met by no test.

**A reading without room: it happens, and the step is right.** It needs a beginning with twice as many nodes on side 1 and an end with twice as many on side 0. Only 1 0 1 0 1 0 … and 0 1 0 1 0 1 … do that. The earlier "steep" test words used 2 0 2 0 …, which has as many nodes on both sides. With words of that shape about 1 pair in 40 of those that end by (S1) meets it.
* *Example, original rule:* 1012101010101010101010101010101101110201010101012101022111010212002101001121012100, 141 nodes, p = 32, q = 38. The good letter is the 32nd, M has 21 nodes on side 1, and condition 3 asks for 23.
* *Test:* 8,518 such pairs at distance 32 went through the writer's own route, with the large tables: read backwards, 391 by four pieces, 6,469 by table H, 1,658 by table L. All 8,518 labellings are right from the definition ([`original_rule.py`](check_lobster_middle_low/original_rule.py), [`original_route.cpp`](check_lobster_middle_low/original_route.cpp)). The words are drawn for a fixed time, so another machine gets other counts.

**Table H reached through (S1): no such word exists.** *Proof.* (S1) means b(w_{i\*+1}) ≤ q, with at least 19 nodes after W_{i\*}; so these have at least 6 on side 1 (F3: 19 ≤ 3b + 1). Suppose W_i is heavy and i + 1, …, i\* are light and bad. Lemmas A and E hold as above. At each of the k letters 2 at least one node on side 1 enters. So the rest after W_i has at least 6 + k nodes on side 1, and b(L) ≥ b(w_i) − q ≥ 1 + 6 + k. But b(L) ≤ 3 + 2k. So k ≥ 4, against k ≤ 3. ∎ In the same test 325,045 readings ended by (S1), none with a heavy window. So in the original route table H is only entered with at most 18 nodes after the window; its sizes 19 to 25 are not needed.

**The two large tables.** [`check_tables.cpp`](check_lobster_middle_low/check_tables.cpp) is my own checker, written from the text of the first writer's §6. It works each layout out in plain numbers at five points instead of with formulas. Both tables pass at distance 32: 360,066 and 2,853,874 layouts, 0 wrong. The number of unread letters between the two ends is at least 10 (H) and 8 (L) in F, and at least 13 in W: **the readings never meet**. One digit changed: 349,276 of 360,066 refused (H).

**A hole in the writer's checker, without consequence.** `check_low.cpp` fills its list with the exception of Lemma 1 only when it runs without `CC`, so in the runs for distance 32 the test "a piece of 19 nodes is not the exceptional word" was never made. Mine makes it. Four layouts of L ask a piece of 19 nodes, 0 0 1 … 1 0 0, for (0, 8). Its ends are on opposite sides, those of the exceptional word on one side: it is another word. No layout is wrong.

*Referee A's four repairs.*
1. Overlapping readings: replaced by the counts above, and in §5.
2. 756, not 764, start cases of H have a word: this table is no longer used.
3. Why M is the window without one or two letters: §4.
4. What the tests did not meet: this section.

## 9. Who has read it

* **The whole file**, at 32, at 23 and at 17: the [referee on this file](../../tools/meet/referee/lobster_middle_low_onB.md), by hand and with programs written before opening mine. Mended after that report: the citation of Part 1 (§2), p ≥ 1 in Lemma 2 (§4), the values of h for q₁ = 0 (§5), what stops at 22 (§10). The restatement with 23 as the theorem came after the report; the argument was already written for 23.
* The parts shared with the first writer's text (C0, C1, Lemma A without k, the four layers, the order of the pieces, the sums with 9 in place of 7): also referee A.
* For 32 and opposite sides the first writer's route is a second proof: writer, referee A, my checker of its tables.

## 10. Where it stops

* **22 is the end of the room lemma** as it stands (D D′ with k = 2 and e₁ = e₂ = 7). Nothing else stops there: my tables have sizes for 22, the referee's close at 21, and their best bounds for the other five cases are below 20.
* *A lead that gave nothing yet.* Use the last letter i\* at once, without looking for a good one; then e₁ ≤ 2. If the first spine node can be on place 0 of its layer in both readings, linear programs give C ≤ 13. But a bad letter needs it on place 1, and then they gave 26 (one reading) and 30 (both), with beginnings of at most 3 letters. Longer beginnings do better, but 0 0 2 0 0, 0 0 2 1 0, 1 0 2 0 0, 1 0 2 1 0, 1 1 1 1 0 and 1 2 1 1 0 have no labelling of that kind for an odd number of letters up to 5. Dropped; the programs are not kept.
* Not covered: regular stretches of 6 letters or more; the places 5 to 22; the corners.
* No new literature search. No claim of novelty beyond that of the Middle theorem. Not in Lean.

## 11. Commands

```sh
export SCRATCH_URL=…                                                   # address of the scratch store
sh notes/proofs/check_lobster_middle_low/run.sh DIR                    # the check at 23 and 17: ALL SUMS RIGHT, ALL SHOWN (25 seconds)
MAKE=1 sh notes/proofs/check_lobster_middle_low/run.sh DIR             # makes all tables anew first (1 minute)
TABLES=1 sh notes/proofs/check_lobster_middle_low/run.sh DIR           # my checker on the two large tables (1 minute more)
TESTS=1 sh notes/proofs/check_lobster_middle_low/run.sh DIR            # the tests of §7 and §8 (2 to 3 minutes more)
python3 src/figs/lobster_middle_low_B.py                               # the picture
```

`end.txt` and `jump.txt` are in the folder. The list of end pieces (`lobster/lob_middle_low_B_small.txt.xz`, 1.3 MB) and the writer's tables (`lobster/lob_middle_low32.tar.xz`) are in the scratch store.
