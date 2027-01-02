# 0 on a named node: trees with many leaves and many other nodes (2 January 2027 UTC)

**Repaired on 2 Jan 2027, after a referee; and the same referee passes the repair; [reader B's proof](proofs/theoremM_B.md) replaces this page; a fresh reader is at work on it, so no status word yet.** [Referee A](../tools/meet/referee/theoremM_A.md) found one gap (route C, the shift by one, small m) and three spares that must be declared start sites; no counterexample to the statement. Both are put right here; the changed lines carry the mark **[R]**. [The repair alone](zero_middle_repair.md), for the next reader.

Brief: [the middle case with a named node](briefs/2027-01-02_zero_middle_case.md). It changes the [middle case](proofs/middle_case_B.md) and its [opening](proofs/opening_B.md).

## Answer first

> **Theorem M** (argument below, computer-assisted in one finite table; **[R]** one referee found a gap, the repaired text is not yet read, so without a status word). *For each η > 0 there is a size from which, in every tree with at least ηn leaves and at least ηn other nodes, **every node that is not a leaf can carry 0**.*

> **The leaves, and why the brief's sentence is false as it stands.** *A leaf v is the far end of a bare path. Let p be the first node on the way from v with three or more neighbours, and T′ the tree without the path. Then v can carry 0 in T exactly when p can in T′ (leaf rule, [README §15](../README.md)). So v can carry 0 if T′ still has at least ηn/2 nodes that are no leaves. If it has fewer, T′ belongs to the case "few non-leaves", and there the answer can be no.*

*The kind of tree that fails* (**Fails**, by the Proved divisor rule of README §15). Two stars with a and b leaves, joined by a middle node, a + b + 2 a prime, and a long bare path hung at the middle node; v is the far end of the path. With a + b about n/2, half the nodes are leaves and half are not, and v can not carry 0. There are such trees of unlimited size. The smallest stars: a = 2, b = 1.

**What this gives, if it stands.** (1) In the middle case, for large n, Van Bussel's conjecture (2004: the only nodes that can not carry 0 are ends of bare paths at the middle of two stars) holds for all nodes but the ends of very long bare paths. (2) Those ends are now a question about trees with few non-leaves only. So for "0 on every node of every large tree" two cases are left, few leaves and few non-leaves.

![left: a tree where v can not carry 0; right: a tree with the new start, and its linear diagram](../figures/zero_middle_case.png)

*Real trees* ([script](../src/figs/zero_middle_case.py); both facts re-checked there by an exact search). Blue: the start, v on 0, its neighbour w on N, one more neighbour of each. Orange: f fills the right end.

**What made it work.** One thing was missing in the later steps: a node with very many neighbours at the *high* end. It can be forced. If v has very many leaves and its only other neighbour w also has very many, then v on 0 puts w near N. Two remarks deal with it:

* *Mirror.* A piece of the tree that hangs on a high node gets all its moves of the exchange with a replaced by N − a. Every length is the same as before (§3).
* *Two steps away.* A high node does harm only if very many edges lie just behind its neighbours. There are few such "bad" nodes, and the start can always keep them low (§2).

**Method and credit.** The theorem changed here follows F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) (not opened for this unit; I worked from our proof pages, which use §§13 to 16). Dumas (Theorem 8.1, our [reading](papers_read_7.md)) has a named node for trees with many nodes of degree 8 or more; he also puts the longest edges at the named node first. The conjecture on exceptions is Van Bussel's.

**Weakest points, for a referee:** **[R]** the free-shift lemma in §1 (new); §3, rows 4 and 6 (nodes next to a high node); no new value of N(η) is worked out.

## Words

| word | meaning | example |
|---|---|---|
| left i, right j, place | number i; number N−j; the edge between them has length N−(i+j), its place is i+j | w on right 0, u on left 2: place 2 |
| site, mobile, contact, local number, slot, feeder, centre, offer | as in the [opening](proofs/opening_B.md) and the [middle case](proofs/middle_case_B.md) | |
| start site | a node the start puts near an end; *low* on the left, *high* on the right | v, u low; w, t high |
| ordinary site | every other site, on X + a small multiple of Λ′ | |
| offset | how far a start site is outside the free numbers 0..M | v on left 0: X |
| f | the first feeder, a busy node on left X | 1 in the figure |
| bad node | its neighbours that are no leaves and have degree ≤ D\* have degrees adding to at least µn, µ = δ/100 | a node with n/40 neighbours that carry 10 leaves each |
| prepaid | a place paid by an edge from an ordinary site to a high start site | site on 480, w on right 0: place 480 |
| W | the nodes of even degree, when there are few ("even case") | |
| end hub | a feeder with only leaves besides its neighbour towards v | f in the figure |

## 1. The new Lemma O2

> **Lemma O2′.** *Lemma O2 holds for every node v that is no leaf with v on left 0 or right 0, with these changes:*
>
> * *new: there are start sites, at most 20 in routes A, B and at most 5ℓ in route C **[R]** (the spares x₁, y of routes B and those paid from Q are among them). Low ones have offset at most X; high ones at most S. None of the high ones is bad. In routes A, B the offset of low ones is at most 5 (a few lie inside, at local numbers 1 to 2L, and behave like ordinary ones);*
> * *(2) edges between an ordinary site and a high start site are among the S paid ones;*
> * *(3) also: every interval of r free local numbers, not only those at the ends, contains at most 2δr+C used ones;*
> * *(5), (6) speak of ordinary sites; f is on local 0;*
> * *(7′) if E contains all nodes of even degree, their numbers add up to an even number (in place of: each is even);*
> * *(1), (4), (8) and "one feeder on local 0" as they stand, constants aside.*

(v on N: replace each number a by N−a in the finished labelling.)

**What the later steps ask of the opening, item by item.**

| asked | by | given by |
|---|---|---|
| the S longest lengths once each, both ends filled | (1) in §3, §7 steps 1, 4 | §§1, 2 below |
| few used numbers near both ends | (6), step 4 | item 3 |
| offers | step 1 | item 4, same centres or fed nodes |
| ordinary sites low, few | (3), Lemma C | items 5, 6 |
| every site low | the exchange, (3), (6), Lemma C | **not given**; replaced by §3 |
| no node but a site has two sites as neighbours | Lemma 1, (b) for D₀ | all start nodes are sites and take part in the closure |
| all even sites on even numbers | §8 of the middle case, only through the sum | (7′) |
| balls, fed components | steps 2, 3, 5 | unchanged; the start has no ball |

### Routes A and B

1. **Order.** Choose the feeders as before, but with 40S **[R]** usable neighbours in all if there are several (each has fewer than 3S; so up to 11 **[R]** may be dropped later: a start has at most 9 nodes besides f, and x₁, y). f is one of them; in the one-hub pass it is h. Take the start for v and f from §2. It is a connected set of nodes containing v, and f. All are sites; those next to them that have two sites as neighbours are forced as before. Feeders that lie in the start, other than f, are dropped. **[R]** *Start sites count as members of E* wherever the opening asks for it: a component that holds one is not fed, centres keep their distance from them, the closure begins with them. *In route B the start also contains the spare x₁ of point 6, and in case B1 the node y that holds it* (next to f, in a slot). Each hangs at a node of the start or at f, so the count in point 2 is the same. Only if the high node is the far centre c\* is x₁ a node of a ball, as in the opening, and no site.
2. **Count.** The start is connected, so it and f are two components of the forest of sites, and each forced node removes one. So before the r-th feeder there are at most 4(r−1) ordinary sites, f included, as before; before the j-th node of E at most 4j−2. Items 5 and 6 keep their numbers.
3. **Different lengths.** Lengths between ordinary sites are multiples of Λ′, and those between an ordinary site on a and a start site on offset o are a−o, with |o| ≤ 2L. They agree only if a and o agree. So no multiple is lost by the start.
4. **(7′)** If some node of W is not in the start, it is an ordinary site; give one such node the number (multiple of Λ′)+Λ′/2+1 if the sum needs it. **[R]** This changes the parity of its number, as 4 divides Λ′/2 (the number itself is X + this, and X may be odd); and by its remainder it makes no two lengths equal. If all of W is in the start, the table of §2 gives an even sum.
5. **Prepaid places.** An ordinary site on left a next to right j pays a+j. These places are different (remainders, as in 3) and below S. When a slot has a prepaid place, fill it with a *filler* without paying. At most one for each ordinary site, so at most 150S/g, or 80S/ρ, more fillers; there are enough (opening, §§4.2, 5). Jumps skip prepaid places. A window for a fresh slot contains at most one or two slots with a prepaid place; 16 values less 8 leaves a choice.
6. **Route B, first centre.** It used the spare of the node on right 1. Now it uses a spare of a high start node, on right j₀ ≤ 9 ("spare" in §2). This spare x₁ lands on left v₁+p−j₀, local number below 2L. **[R]** It is a start site always (point 1); it is low, so it may be bad, busy or of any degree. If it is in W, the parity of v₁ is chosen for it. The centres are ours to choose outside W.
7. **Route A.** Choose the numbers of the jumps at distance ≥ Λ from each other: at most 20Λ′y/ρ ≤ c₀δ³y/50 came before, each excludes 2Λ more, far fewer than y/2. This gives item 3 for every interval. In B and C the old distances give it.
8. g₀ and the condition on ρ are taken 20 times larger, for the larger number of feeders; and g ≥ 10⁶/µ. **[R]** (At most 43S usable neighbours in place of 6S: a factor below 8.)

### Route C

There is no feeder, and busy nodes have total degree below s′n. So **no node is bad**: at most (g+1)s′n edges lie behind the neighbours of a busy node, a constant number behind those of another. Any node may be high.

*A long path from v.* Some node is at distance at least 2ℓ−1 from v: otherwise each of the at most s′n+1 components of F has at most 2g^(2ℓ−2) nodes, in all fewer than n, as s′ = ηg^(−2ℓ). So there is a path Q = q₀q₁… of 2ℓ nodes from q₀ = v. Let t be another neighbour of v. **[R]** Start sites are: if W is not inside, q₀, …, q_(ℓ−1) and t; if W is inside, all of Q, the node r below, and every neighbour off Q that pays a place below 12ℓ (at most 48). They are fixed before the closure and before any ordinary site gets its number: the places below 12ℓ depend on Q alone, as prepaid places are at least X > 12ℓ. The other paths are as before, far from them.

*Placement.* The first path is a beginning of Q: v on left 0, q₁ on right 0, q₂ on left 1, and so on. The rule goes on as in the opening, with three changes:

* "separately" uses a number u ≤ 0.3h in place of h/4. The count stays: a number y comes from a place h′ ≤ 0.505h/0.7 < 0.73h, and 1.01+4·0.73 < 4. There are always enough branch nodes: from h = 2ℓ−2 on at least h/(4ℓ) paths lie at or below 0.3h;
* when a place is prepaid (site on local a next to right j: X+a+j), a filler without an edge takes the next number. Ordinary sites avoid numbers that repeat a length or a prepaid place; this costs each at most two more multiples for each earlier site, and with no feeders the bound 20jΛ′ stands;
* *(7′).* X = λt is even, so ordinary sites are even, and one of them can be given the other parity **[R]** as above.
  * *W is not inside q₀, …, q_(ℓ−1), t:* the first path is q₀ … q_(ℓ−1). The place ℓ−1, where the next path begins, is paid by v with t on right ℓ−1. The next separate payment comes at 2ℓ−2, and the second path has branch nodes at numbers up to ℓ/2+ℓ/40 ≤ 0.3h.
  * *W is inside* **[R, this whole point]**: the first path is all of Q (counted as two). Let q_m, m < ℓ, be the last node of W on Q. All later nodes of Q but the last have odd degree, at least 3, so each has a neighbour off Q, its spare; those on the left serve as branch nodes up to h = 12ℓ: always at least 0.1ℓ−2 of them at or below 0.3h, against at most 96Λ excluded. These spares are high start sites, on right numbers up to 12ℓ. If t ∈ W, it is an ordinary site, and sets the parity. If t ∉ W and the sum is odd, use the *free shift*:

    > **Free-shift lemma.** *Let all of W lie on q₀, …, q_m, and let the sum over W be odd when Q is placed by the rule (q_k on number ⌊k/2⌋ of its end). Then there is k with 1 ≤ k ≤ m such that q_(k−1) has a neighbour r off Q and the number of nodes of W among q_k, q_(k+2), q_(k+4), … is odd. Put r on the place meant for q_k and go on with Q. Then the sum is even, and no number and no place is left open.*

    *Proof.* Let c_k be the parity (0 or 1) of the number of nodes of W among q_k, q_(k+2), …. *What the move does.* r is joined to q_(k−1), so it pays the place that q_k would have paid; q_k takes the next number of the same end and pays the next place, and so on. So q_k, q_(k+2), … move by one, all others stay, and the sum changes by c_k. *Which k are allowed.* k = 1, with r = t, as v is no leaf; and each k with q_(k−1) of degree 3 or more. *Suppose c_k = 0 for every allowed k.* Then c₁ = 0: W has an even number of nodes with odd index, N drops out of the sum, and the sum is Σ⌊k/2⌋ over q_k ∈ W, which is c₂+c₃+…+c_m mod 2 (q_k is counted in c_k, c_(k−2), …, down to c₂ or c₃). Now take k ≥ 2 with c_k = 1. Then k is not allowed, so q_(k−1) has degree 2 and is in W. So c_(k−1)+c_(k+1) is odd: exactly one of the two neighbours of k in the list has value 1 as well. So the ones in the list c₁ = 0, c₂, …, c_m, c_(m+1) = 0 come in pairs of neighbours, and their sum is even. But it is odd. ∎

    No payment in turn, no filler, no spare of a later node: the first 2ℓ or 2ℓ+1 places are paid by edges of one connected piece. r is not in W (it is off Q, all of W is on Q), so nothing else changes the sum. The last far path may end a node or two earlier, as with fillers.

[`routes.py`](../src/glue/middle_zero/routes.py) carries out B and both forms of C with numbers (**[R]** its form 2 is the old shift; the new one is in [`free_shift.py`](../src/glue/middle_repair/free_shift.py), on real trees).

## 2. The starts

A start is a list of nodes near v with their places on the left and the right. Together with the slots that f fills by then it pays the places 0, …, h−1 once each and fills left 0..X−1 and right 0..h−X−1. Typical ones (A–B is an edge; "next" is the first open slot and the place it pays):

| when | left | right | edges, by place | next |
|---|---|---|---|---|
| **usual**: v has neighbours w, t; w has one more, u | 0 v, 1 f, 2 u | 0 w, 1 t | v–w, v–t, w–u | 2 pays 3 |
| the same with v high (a neighbour z of v is bad) | 0 z, 1 f, 2 u | 0 v, 1 t | v–z, z–t, v–u | 2 pays 3 |
| f two steps away: v–w–f | 0 v, 1 f | 0 w | v–w, w–f | 1 pays 2 |
| v = f | 0 v | 0 w | v–w | 1 pays 1 |
| f the only node of even degree: f must be even | 0 v, 1 y, 2 f, 4 b | 0 w, 2 t | v–w, w–y, v–t, (f: 3), w–b | 3 pays 5 |
| W = {v, z}, v's other neighbours are leaves, z has one further neighbour b, bad (c, c′ next to b; r, r′ next to c) | 0 v, 1 b, 2 r, 3 f, 5 r′ | 0 leaf, 1 z, 2 c, 4 c′ | v–leaf, v–z, z–b, b–c, c–r, b–c′, (f: 6), c–r′ | 5 pays 8 |
| f an end hub next to v, v of degree 2, u its other neighbour, s next to u | 0 u, 1 f, 2 x\* | 0 v, 1 c\*, 2 s | v–u, v–f, u–s, c\*–x\* | 3 pays 4 |

(c\*, x\*: a centre far away and one of its spares; route B only.)

> **Lemma S.** *Let v be no leaf, and the tree large. Then for a suitable f there is such a start with v on left 0 or right 0, no bad node on the right, lengths between low nodes different, and with no odd sum over W if all of W is in it. In route B there is also a high node with a spare.*

*Proof, with one table made by machine.* [`starts.py`](../src/glue/middle_zero/starts.py) asks about the tree near v, one question at a time: is this node a leaf, of degree 2, of odd degree ≥ 3, of even degree ≥ 4, bad; is f next to this node? After each answer it looks for a start that fits everything still unknown, and asks again if there is none. It always ends.

| run | what f is | shapes, W small | shapes, W ignored |
|---|---|---|---|
| A, B1 | anywhere | 398 | 34 |
| B2 | an end hub, or v itself; a spare is asked for | 540 | 43 |
| B3 | next to no node of the start, save a bad one; a spare is asked for | 283 | 21 |

No shape is without a start; at most 12 questions. What the runs rest on:

* *W.* If W has at least 20 nodes, one of them is outside the start, and the runs that ignore W serve. Otherwise all but 20 nodes have odd degree, and a bad node has enough neighbours of odd degree ≥ 3 with no neighbour in W. In a tree with N edges N ≡ |W|+1 mod 2; so the parity of N−j is known when W is.
* *Small neighbours of a bad node* have degree ≤ D\*, so they are not bad for n large, and only one of them is next to f.
* *A shape is dropped* if everything near v ends in leaves: then the tree has too few non-leaves.
* *Which run in route B.* (B1) f has a neighbour away from v that is neither a leaf nor bad: put it in the first free slot; it has the spare. **[R]** This neighbour y and its spare are start sites (§1, point 1), so y may be busy or in E. (If it is in W, choose among the free slots one of the right parity.) (B2) All those neighbours are leaves. (v = f: one neighbour that is neither a leaf nor bad is on right 0.) (B3) Otherwise f has a bad neighbour. Also if a bad node turns up in B2, go to B1 or B3 by the next lemma. In the one-hub pass f = h has at least βn/2 small neighbours that are no leaves: always B1, or v = f.

> **Lemma F.** *In route B let z be bad, and P a set of at most 30 nodes. Then z itself can be the feeder, with case B1, or there are feeders with 31S usable neighbours in all, none in P ∪ {z} and none next to a node of P other than z.* (**[R]** read 40S for 31S, as in §1.)

*Proof.* At most 4|B|+(1/K₁+θ)n+4S ≤ µn/100 edges at busy nodes are not usable (|B| ≤ 2n/g, g ≥ 10⁶/µ). Let x run over the small non-leaf neighbours of z. (i) *The busy x have degrees adding to at least µn/2.* A node of P other than z is next to at most one x, as the tree has no cycle. Leave these and P out; what remains has degree sum at least µn/3, and those with fewer than half their neighbours usable at most µn/50. So at least µn/10 usable neighbours are there. (ii) *Else the others have.* Their degrees are at most g, so there are at least µn/(2g) of them, each in its own component of F. If half are good, z has at least µn/(8g) usable neighbours, and has neighbours that are no leaves and not bad: B1. If not, at least µn/(4g) components have an edge to another busy node, and these busy nodes are different for different x (no cycle); again each node of P other than z is next to at most one. Their degrees add to at least µn/5, and we go on as in (i). α is small after µ/g, so all these numbers exceed 40S **[R]**. ∎

*Second program.* [`check.py`](../src/glue/middle_zero/check.py) makes random trees, answers the questions from the tree, puts the start on it and tests it from the edges with its own code: 6,951 usable trees over the six runs, 619 of them with all of W in the start. No failure, and no tree for which no answer fits. (**Observation.**) 

*Third program, a complete second check* **[R]**. [`parity_second.py`](../src/glue/middle_repair/parity_second.py) is built on the referee's enumeration and shares no code with `starts.py`. It first finds a start P for each shape with the parity ignored. A tree is finished if some node of W is outside P, or the sum is even. In all others W is a known set of nodes of P, so *every other node has odd degree*, and a second search has few answers to follow. Result: 2,688, 4,775 and 3,635 pairs of a shape and a set W with odd sum (runs A, B2, B3); 44,770 shapes after further questions; none without a start. With the referee's three complete runs for W large, both halves of the table are now checked twice. (**Observation** about the programs; 2½ minutes.)

The table is the only machine step: **machine-only** for now. In each shape the start can be checked by hand in a minute (`starts.py -v` lists them); that no shape is left out rests on the program. A shorter list by hand, of about 20 starts, looks possible; I have one in outline for the runs without a spare, not checked.

## 3. The later steps with start sites

Word for word as in the [middle case](proofs/middle_case_B.md), except for these places. Let a start site have offset a: low, a contact with number z has length z+a; high, M+a−z. Here a ≤ S ≤ αn, and a ≤ 5 for low ones in routes A, B.

| | place | change | why it is enough |
|---|---|---|---|
| 1 | §4.1, even totals; [supplies](proofs/supplies_B.md) §§3.1, 3.4 | high sites stand at 1 in place of 0. Before the exchange a contact has length 1−z, uniform as before. *Type III:* x with a contact at a high site makes its moves, and its partner leaf its own, with every number reflected. *Type II:* the share of the moves that belongs to leaves at high sites is reflected, at x and at the leaf. *Type I:* nothing | reflection leaves every length as it was. Both roles of a move are reflected together, so numbers still balance. Masses and densities are the same. Rounding: M−⌊Hz⌋ and H(1−z) differ by at most 1, as (2) needs |
| 2 | (3) | moving a start site from local 0 (or M) to its offset changes each length by at most δ in all, except that lengths up to S+R may lose | the laws of a node are continuous in z with slope at most 8 (the densities of the moves are, pieces of straight lines that end at 0), and e has its own shift. So for each contact the chance of a length changes by at most (8a+20)/H². At most H contacts: 8α+20/H ≤ δ |
| 3 | §4.3, causes of a change | new cause: the contact at a start site is longer than M | that is z > M−a or z < a: chance ≤ 2(a+1)/H ≤ 3α. With α ≤ δ³ the sum stays below 5δ. A new number in the middle third is always allowed |
| **4** | (6), long lengths | a node x next to a start site is always changed when its number is in the end zone of row 3. Then its *other* edges of long length are lost | high sites are not bad: fewer than µn such edges behind each, at most 20 of them, each with chance ≤ 3/H at one length: at most 60µ ≤ 0.6δ for each length. Route C: at most 5ℓ·const+2gs′n edges. Low sites in A, B: only 5 numbers are in the zone, so over *all* lengths together at most 2·5·2 for each: below ωH. The contact of x itself is not lost: if its length is M−j ≤ M, x is not in the zone |
| | | neighbours x that are leaves, or sites | they have no other mobile edge |
| **5** | (6), hits of used numbers | a contact of length M−j at a start site has its number at a+j (or M−a−j), not at the very end | item 3 of O2′: every interval of r numbers has at most 2δr+C used ones |
| | so | (6) reads r−218δr−80ωH, and T(j) ≤ 300δj stands. In (5) the load grows by 84δ in place of 83δ: 200δ·½ still covers it | |
| **6** | (6), second claim; windows | no window has its parent at a start site, except at h | many hubs: at most 20·βn are dropped, β = ηλ_I/2000 (take a further factor 20 in β); route C: at most s′n+5ℓg. One hub: all windows are at h, and h is f, low, on local 0 |
| 7 | Lemma C, listed sites | number y goes with length y+a or C−y, C = M+a. Put blocks that are carried to each other by y → C−y (routes A, B), and by y → y+X as well (route C), into one *class*, and draw one uniform number for each class. Cut the blocks so that they fit, W a few times larger to cover differences of at most 13ℓ **[R]** among the start sites | number and length of each contact lie in one class, but for the borders, which are dropped as before. So "nothing twice" holds. A class has at most 20/α blocks, as X ≥ S/3 in route C. So b grows by the factor 20/α, and α comes before λ |
| 8 | Lemma C, sites not listed | number and length determine the site up to two choices, one low and one high | C₂ twice as large |
| 9 | §7, steps 1 to 6 | a start site is one of the "given whole numbers less than 0.1H outside 0..M" of list 3 | already in the statement |
| 10 | §8, parity | (E) is used only as a sum | (7′) |
| 11 | Lemma R, Lemma P, Lemma Q | none | a contact length still fixes one node |

**Order of the constants.** µ = δ/100 directly after δ; everything else keeps its place. Each changed constant uses earlier ones only. I have not computed a new N(η).

*Why "bad" can not be dropped.* Let w be high with n/(40) neighbours x, each with 30 leaves. A length M−j, j < S, needs one end below j. If x is that end, the edge w–x would have a length already used. So all long lengths must come from leaves near 0 and x near N, twice as often as the laws offer. In the other direction nothing is lost, if w is low in routes A, B, where its offset is at most 5.

## 4. The hard nodes, one line each

| v | line |
|---|---|
| a leaf | leaf rule: go to the end of its bare path; "no" is possible only if T′ has few non-leaves |
| one neighbour besides a leaf | usual start with t the leaf; W = {v, z} needs the longer starts of §2 |
| very many leaves | v low, its leaves are contacts; or v high (row 1) |
| very many neighbours that are no leaves | if bad, v is low and w, t are two small neighbours |
| a busy node, also the first feeder itself | v = f on left 0 |
| all neighbours very large | they are sites; the high one is not bad, or v is high and they are all low |

## 5. Guess against result

| guess before running | result |
|---|---|
| the brief's sentence is false for ends of long bare paths | yes |
| true for every node that is no leaf | yes, by the argument above |
| a high node with many neighbours: mirror the exchange; keep low a node with many edges two steps away | yes, both |
| parity costs the most cases | yes: 1,221 of 1,319 shapes |

## 6. Not done, and next

* The few-leaves case (point 4 of the brief) was not started.
* The long-path leaves need 0 on the named node p in trees with **few non-leaves**, where the stars with a + b + 2 prime are real exceptions. [Theorem Z](zero_anywhere.md) is the first step there. A named node in that case would finish two cases at once.
* A referee should attack rows 4 to 7 of §3 and the list "what the runs rest on" in §2.

All programs: [`run.sh`](../src/glue/middle_zero/run.sh), about five minutes; **[R]** for the repair [`run.sh`](../src/glue/middle_repair/run.sh), about three.
