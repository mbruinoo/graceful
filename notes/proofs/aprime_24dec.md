# One end of the spine on 0 or 1, the other end far out (Statement A′)

**Theorem A′.** *Let w be a word without 0 0 0: a caterpillar with at most 3 edges at every node and no three bare spine nodes in a row. Let it have n ≥ 28 nodes, and let G be the size of the side of its last spine node. For p = 0 or 1 and every place q with*

> μ(n) ≤ q ≤ G − 1,  μ(n) = ⌊8n/25⌋ − 3,

*there is an α-labelling with the first spine node on place p and the last one on place q, unless the parity rule (§2) excludes it. For 18 to 27 nodes the same holds for every q ≥ 4.*

**Verdict: proof complete, my check passes.** Status: **Proved**, with a computer-checked base. **By hand from 66 nodes on**, given two finite facts found by program: the same statement at 18 to 65 nodes (§6), and a lemma about short pieces of 25 to 32 nodes (§3). Each has at least two separate programs (§6). *Added by the helm, 24 Dec 2026:* the Case 2 of this file (§5.2, §3) was new when written; referee A has since attacked §3 and §5.2 and what they lean on: holds, no repair ([report, §7](../../tools/meet/referee/base_A.md)). The Case 2 that referee A did pass gives the same theorem from the older texts. No novelty claim.

![the two cuts](../../figures/aprime_cuts.png)

*One tree, two requests, two cuts; both labellings are real ones. Script: [`aprime_cuts.py`](../../src/figs/aprime_cuts.py).*

This is reader B's file, with its own programs ([`check_aprime/`](check_aprime/)). First writer: [`SUM.md`](../../src/catpos/SUM.md), [`BASE.md`](../../src/catpos/BASE.md), [`SUM_PARITY.md`](../../src/catpos/SUM_PARITY.md). Referee A: [`sum_A.md`](../../tools/meet/referee/sum_A.md), [`base_A.md`](../../tools/meet/referee/base_A.md). What I changed is in §7. **What the theorem does not give:** every place of every *inner* node, so [Conjecture H](../../src/catpos/HALF.md) stays a **Conjecture**. §8 is a further lead: the far end alone takes *every* place.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word w, step | the spine read from one end, steps 1, …, L: 1 = spine node with one leaf ("leafed"), 0 = bare spine node. n = L + number of 1s | 0 1 1: spine a – b – c, a leaf on b and one on c, 5 nodes |
| 1^k | k leafed steps in a row | 1^3 0 = 1 1 1 0 |
| side, place, depth | the two colour classes are the sides; a *place* is a position on the own side, 0, 1, 2, … from the outer end; depth = (size of the side) − 1 − place | |
| extreme | place 0 or the last place of a side | |
| α-labelling | the places fill both sides, and the sums of the two places along the n − 1 edges are 0, …, n − 2, once each | path a – b – c: a, c on 0, 1 and b on 0: sums 0, 1 |
| inside out | every place replaced by the depth; this turns an α-labelling into an α-labelling | |
| demand (w, p, q) | first step on place p, last step on place q (different places if both are on one side) | |
| two-node | a node with exactly two neighbours: an inner step 0, or an end step 1 | |
| G, H | the side of the last step and its size; the other side and its size | |
| x, y, z, u | w = x\|y is cut; z = last step of x, u = first step of y. P = number of nodes of x on the side of z, Q = number of nodes of y on the side of u, G_x = number of nodes of x on side G | |
| free | a piece is free (for a demand) if it has a two-node whose place is not known (§2) | 1 0 1 1 |
| y read backwards | y as a word from its last step to u; a demand (y backwards, c, d) puts the last step on c and u on d | |

**From tree to word.** The spine may be taken as the path of all non-leaves: an end node with one leaf gives 1, one with two leaves gives 0 1. The theorem holds for every word, so also if a spine end is itself a leaf (letter 0). A stretch of a word without 0 0 0 is again one.

## 1. Four facts

**Joining rule** (Classical: Kotzig 1973, Lemma 5). *Let x and y have α-labellings with (place of u) = (depth of z) = d. Keep the places of x and let each place of y grow by the number of nodes of x on the same side. This is an α-labelling of w = x|y.* The sums of x are 0, …, |x| − 2, those of y become |x|, …, n − 2, and the new edge has (P − 1 − d) + (P′ + d) = |x| − 1, where P′ = |x| − P is the number of nodes of x on the side of u.

So (w, p, q) is met as soon as, for some d,

> **(x, p, P − 1 − d)** and **(y backwards, q − G_x, d)** are met.  (J)

**Sizes.** *Each side of a word with m nodes has at least (m − 1)/3 nodes and at most (2m + 1)/3*: every edge has one end on the side, and a node has at most 3 edges.

**Zigzag** (Classical, Rosa 1967). *A caterpillar has an α-labelling with a given end of a longest path on place 0.* The first step of a word is on place 0 in one of them: if its letter is 0 it is such an end; if it is 1 its leaf is, and the sum 0 then puts the first step on 0.

**Arithmetic of μ.** Put μ(m) = ⌊8m/25⌋ − 3 for all m ≥ 24.
* (M1) μ(a + b) ≥ μ(a) + μ(b) + 3.
* (M2) If Q ≥ (m − 1)/3 and m ≥ 24, then Q − μ(m) ≥ 3. (For m ≥ 25: m/75 + 8/3 ≥ 3. For m = 24: 8 − 4.)
* (M3) If P ≥ (m − 1)/2 and m ≥ 24, then P − 7 ≥ μ(m). (For m ≥ 25: 0.18 m − 4.5 ≥ 0. For m = 24: 12 − 7 = 5.)
* (M4) μ(24) = 4, and μ(n) ≥ 18 for n ≥ 66.

For 25 to 27 nodes the formula gives 5; the theorem has 4 there. In the hand part only the formula is used.

## 2. The parity rule

**Known places.** In a demand (w, p, q) the first and the last step have a known place. One more case: *if an end step has letter 0 and stands on an extreme place, its neighbour stands on the same extreme place of its own side.* (On place 0: the sum 0 needs an edge between two nodes on place 0, and the end step has only one neighbour. On the last place: turn inside out.) If this neighbour is a bare inner step, we call its place *forced*. All other inner two-nodes are unknown. The demand is **free** if some two-node is unknown.

**The rule.** Let A and B be the sizes of the sides. If the places of all two-nodes are known, put

> D = (number of two-nodes on odd places) + (A − 1)(B − 1), mod 2.

**A demand is excluded if it is not free and D = 1. Otherwise it is allowed.**

*Why:* every α-labelling has D = 0. The sum of all edge sums is (n − 1)(n − 2)/2; it is also the sum of all places, each counted as often as its node has neighbours. Mod 2 the two-nodes drop out; the rest is arithmetic ([`sameside_24dec.md`](sameside_24dec.md) §1). The same count shows, for any filling of the places (sums may repeat):

* **(D1)** if (place of u) = (depth of z), then D(w) = D(x) + D(y).
* **(D2)** *D of some shapes.* The zigzag has D = 0, so by changing one place:
  * 1^k 0 with the first step on p: D = p mod 2. For 0 1^k with the last step on t: D = t mod 2.
  * 0 1^k 0: never excluded, it has no two-node.
  * 0 0 1^k 0 with the first step on 0, and 0 1^k 0 0 with the last step extreme: D = 0.

**Which demands are not free?** *If z (or u) is not on an extreme place, x is not free exactly for:* 1^k, 0 1^k, 1^k 0, 0 1^k 0 (no inner bare step), and 0 0 1^k, 0 0 1^k 0 with p = 0. (For x with p ≤ 2; the last place of the first step's side is never p, as sides have more than 3 nodes.) The mirror image holds for y, with "the last step is extreme" in place of p = 0.

**(D3) How a piece looks at d.** Let d run over values that keep z and u off the extreme places.
* A free piece allows every d.
* A piece that is not free and has a *leafed* step at the cut: d enters D by its parity, so exactly the d of one parity are allowed. We say the piece *picks*.
* A piece that is not free and has a *bare* step at the cut: D does not depend on d. By (D2) it allows every d, with two exceptions, in which it allows none:
  * **T1:** x = 1^k 0 and p = 1.
  * **T2:** y = 0 1^j and the last step on an odd place of y.

**(D4) If both pieces pick,** do they pick the same parity? Yes, if every two-node of w is known: then D(w) = 0, as the demand is allowed, and (D1) applies. All two-nodes of x and y are known, z and u are not two-nodes of w, so the only way out is a node forced in a piece but not in w. For x this cannot be, as p is the same in w. For y: the last step has the same depth in y and in w, so it can only be that it is on place 0 of y:
  * **T3:** y = 1^j 0 0 with the last step on place 0 of y, and x picks.

*So: if none of T1, T2, T3 holds, some parity of d is allowed by both pieces.*

## 3. The Tail Lemma (by program)

> **Tail Lemma.** *Let y be a word without 0 0 0 with 25 to 29 nodes, or with 30 to 32 nodes and all steps leafed from step 5 to step L − 2. Let t be any place of its last step and π a parity. If the demand "last step on t, first step on a place of parity π, not extreme" is allowed, it is met with the first step on some place d with 1 ≤ d ≤ 6 and d ≡ π.*

Sides here have at least 8 nodes, so d is never extreme. Checked: all 136,601 words, all t and π (3.8 million allowed demands), nothing open (§6).

## 4. What is carried along

**I(n)**, for n ≥ 24: *every allowed demand with n nodes of these four kinds is met.*

| kind | word | p | q |
|---|---|---|---|
| **A** | any without 0 0 0 | 0, 1 | ≥ μ(n) |
| **C** | 1^k | 0, 1, 2 | ≥ μ(n) − 1 |
| **Z** | 0 1^k | 0, 1 | ≥ μ(n) − 1 |
| **E** | 1^k 0 1 | 2 | ≥ μ(n) |

C, Z and E are helpers; A alone is one value of d short for family F and for T3 in §5.

**Claim.** *Let n ≥ 66 and let I(m) hold for 24 ≤ m < n, and the Tail Lemma. Then I(n).* With the base of §6 this gives the theorem.

## 5. The cut

Take an allowed demand (w, p, q) of kind A, C, Z or E. So q ≥ 18 in A and E, q ≥ 17 in C and Z.

**The main cut.** *Cut after the last step on side G with G_x ≤ q.* From one step on G to the next, G_x grows by 1 or 2 (the step itself, and the leaf of the step between, if there is one). At the last step of w it is G ≥ q + 1. So G_x = q − c with **c ∈ {0, 1}**; z is on G, u is on H, P = q − c. And

> (∗) if c = 1, then u is leafed,

as the next step on G brings G_x to at least q + 1.

### 5.1 Case 1: y has at least 26 nodes

By (J) we ask **y backwards for (c, d)** and **x for (p, P − 1 − d)**.

*The pieces are of the four kinds.* For w of kind A both are of kind A. For C: both 1^·. For Z: 0 1^· and 1^·. For E: x = 1^·, with p = 2 of kind C; y contains the end 0 1, and is of kind A.

*Sizes.* x has at least 24 nodes also after every move below. In A: G_x ≥ 17, so |x| ≥ (3 · 17 − 1)/2 = 25. In the other kinds, and after the moves that shorten x (T1 with c = 0, T3), x is 1^i, 0 1^i or 0 0 1^i with i ≥ 15. The only move that shortens y takes 2 nodes from it.

*The range of d.* Let θ(x), θ(y) be the thresholds of the kinds of the pieces: μ or μ − 1. Allowed are θ(y) ≤ d ≤ P − 1 − θ(x), that is P − θ(x) − θ(y) values. We always use the two lowest, θ(y) and θ(y) + 1. *They exist if*

> **P − θ(x) − θ(y) ≥ 2.**

By (M2) both are at most Q − 2, and at least 3; the place of z is at least θ(x) ≥ 3 and its depth at least 3. So z and u are not extreme, and §2 applies.

*Count for the main cut.* A and E: P − μ(|x|) − μ(|y|) ≥ q − c − μ(n) + 3 ≥ 3 − c ≥ 2. C and Z: P − (μ(|x|) − 1) − (μ(|y|) − 1) ≥ q − c − μ(n) + 5 ≥ 4 − c ≥ 3.

*Parity.* Two consecutive values of d contain both parities. So we are done by (D4), unless T1, T2 or T3 holds. **T2 cannot hold at the main cut:** u would be bare and c = 1, against (∗). T1 and T3 occur only for words of kind A.

**T1 with c = 1.** x = 1^k 0, p = 1, G_x = k + 1 = q − 1, u leafed. *Cut one step later:* x′ = 1^k 0 1. Now z is on H, P = k + 1 = q − 1, G_x′ = k + 2 = q, so the last step is asked for place 0 of y′. The count is q − 1 − μ − μ ≥ 2. x′ is free. y′ is not T2, as the last step is on 0. Done.

**T1 with c = 0.** x = 1^(q−1) 0, p = 1. *Cut one step earlier:* x′ = 1^(q−1), y′ = 0 y, z on H, P = q − 1, G_x′ = q − 1, last step on place 1 of y′. Count ≥ 2. T1 and T3 do not hold (the last step is not on 0 of y′). T2 holds only if y′ = 0 1^j. So we are done except for

> **Family F:** w = 1^(q−1) 0 1^j, p = 1.

*For F cut two steps before the bare step:* x″ = 1^(q−2), y″ = 1 0 1^j. z is on G, P = G_x″ = q − 2, and the last step is asked for **place 2** of y″. Read backwards, y″ = 1^j 0 1 with first step on 2: kind E. x″ is of kind C, with threshold μ − 1. Count: q − 2 − (μ(|x″|) − 1) − μ(|y″|) ≥ q − 1 − μ(n) + 3 ≥ 2. y″ is free, so x″ picks. Done.

**T3.** c = 0, G_x = q, y = 1^j 0 0, and x picks: x = 1^k, 0 1^k, or 0 0 1^k with p = 0. *Cut one step earlier:* x′ is x without its last leafed step, y′ = 1^(j+1) 0 0, G_x′ = q − 1, last step on place 1 of y′. That is not extreme, so y′ is free and x′ picks. Now z is on H. The number P of nodes of x′ on H:
* x = 1^k or 0 0 1^k: x has the same number q on both sides, so P = q − 1. Count ≥ 2.
* x = 0 1^k: x has q ± 1 nodes on H, so P ≥ q − 2. Here x′ = 0 1^(k−1) is of kind Z, with threshold μ − 1. Count ≥ q − 2 − (μ(|x′|) − 1) − μ(|y′|) ≥ q − 1 − μ(n) + 3 ≥ 2.

Case 1 is done. ∎

### 5.2 Case 2: y has at most 25 nodes

Call this y now y₀. The last step of w has depth h = G − 1 − q, and G_{y₀} = G − G_x ≥ G − q = h + 1. So *in every end piece y that contains y₀, depth h exists*; let t be the place of depth h in y. We ask **y for (u on d, last step on t) with 1 ≤ d ≤ 6**, by the Tail Lemma, and **x for (p, P − 1 − d)**.

*Room in x.* If P ≥ (|x| − 1)/2 and |x| ≥ 24, then P − 1 − d ≥ P − 7 ≥ μ(|x|) by (M3). So x's demand is of kind A, C or Z for every such d, and z is not extreme (its depth d is at least 1). *All pieces y below have at most 32 nodes, so |x| ≥ 34.*

*The first cut.* Let cut k be the last one with |y| ≥ 25. So y has 25 or 26 nodes and contains y₀. **If z has at least half of the nodes of x on its side, take cut k; if not, cut k − 1.** Then P ≥ |x|/2 in both cases, and y has 25 to 28 nodes. For cut k − 1: the side opposite to step k has at least (|x| + 1)/2 nodes of x, x here for cut k. Taking away step k and its leaf, if any, costs this side only the leaf; so it keeps at least (|x| + 1)/2 of |x| − 1 nodes, or (|x| − 1)/2 of |x| − 2.

*Parity.* If none of T1, T2, T3 holds, some parity π is allowed by both pieces, and the Tail Lemma gives a d. For E: x = 1^·, y ends in 1 0 1 and is free, nothing can go wrong. For C and Z both pieces pick and nothing is forced. So let w be of kind A.

**T1.** x = 1^k 0, p = 1. *Cut one step earlier:* x′ = 1^k, y′ = 0 y, at most 29 nodes, P = k = |x′|/2. x′ picks. If y′ is not T2 (T3 is impossible, y′ begins with 0), done. If y′ = 0 1^j: *cut one more step earlier,* x″ = 1^(k−1), y″ = 1 0 1^j. y″ is free, x″ picks, P = |x″|/2. Here |y| = 2j ≤ 28, so |y″| ≤ 31.

**T2, not T1.** y = 0 1^j, an odd number of nodes, so at most 27. *Cut two steps earlier:* y′ = ∗ ∗ 0 1^j, at most 31 nodes. It is free: its third step is bare and not next to an end. z is on the same side as before; P falls by 1, or by 2 if the step before z was leafed, and |x| falls by 2 or more, or by 3 or more. So P ≥ (|x′| − 1)/2. If x′ is not T1, done. If x′ = 1^k 0 and p = 1, *cut one step later*: x″ = 1^k 0 ∗ is free, P = k + 1 ≥ (|x″| − 1)/2, and y″ = ∗ 0 1^j is free, as u is not extreme. Done.

**T3.** y = 1^j 0 0 with t = 0, x = 1^k, 0 1^k or 0 0 1^k. *Cut two steps earlier:* y′ = 1^(j+2) 0 0, at most 32 nodes, and the last step is now on place 2. This is not its last place, so y′ is free; x′ picks. The sides of x′ differ by at most 1, so P ≥ (|x′| − 1)/2. Done.

*The Tail Lemma was used for* words of 25 to 29 nodes, and for 1 0 1^j, ∗ ∗ 0 1^j, ∗ 0 1^j and 1^j 0 0 with at most 32: as stated. ∎

## 6. The computed part

Programs: [`check_aprime/`](check_aprime/), written from the definitions. I read both reports, and opened no program of the worker or of referee A. "Not found" is never read as "impossible"; every labelling found by search is tested from the definition.

| what | how | result |
|---|---|---|
| joins in the tables | all 18,220 demands at 2 to 14 nodes against complete search | 0 differences |
| 18 to 24 nodes, q ≥ 4 | search alone ([`direct.cpp`](check_aprime/direct.cpp)) | every allowed demand met: 7,740; 12,500; 19,990; 31,575; 49,875; 78,302; 122,099 |
| 25 to 27, q ≥ 4 | one cut into tables of pieces to 25 nodes ([`tables.cpp`](check_aprime/tables.cpp)), the rest searched ([`small.cpp`](check_aprime/small.cpp)) | 190,067; 294,960; 455,582 met, 0 open |
| 28 to 43, kind A, every word | the same, larger pieces by A′ for fewer nodes | 742,732,070 allowed demands; 50,527 have no such cut, all labelled, 0 open |
| 44 to 107, kind A, every word | a walk that does not list words ([`walk.cpp`](check_aprime/walk.cpp)): 64 sizes | 13 demands left: 010101110101^16 and 010101011101^16 (49 nodes, p = 0, q = 12), and 11 of family F; all labelled |
| C, Z, E, 24 to 110 nodes | joins inside the words with at most one bare step ([`fam.cpp`](check_aprime/fam.cpp)), nothing assumed | all met |
| Tail Lemma | [`tails.cpp`](check_aprime/tails.cpp) | all met |

*The hand part needs* the rows to 65 nodes; 66 to 107 is a cross-check of it.

**Two programs for each.** 
* *Kind A to 65 nodes:* the worker's, referee A's and mine.
* *C, Z, E:* mine, and referee A's `family.cpp` (24 to 82 nodes, with the lower threshold 7⌊n/24⌋ − 4 ≤ μ(n) − 1).
* *Tail Lemma:* `tails.cpp`, and [`tail_second.cpp`](check_aprime/tail_second.cpp), written by a separate agent from the statement alone, without seeing any other program. It uses no tables and no joins. Both find all 3,818,662 allowed demands met, with the same counts of allowed and excluded demands at every size. I read its tester and reran 25 and 32 nodes.
* Statement N in §8 has one program only.

**The walk.** For one demand and given sizes of both sides, read the word from the first step. At each point ask whether a cut here works *whatever follows*. The rest y has a known size and known sides; if it has an inner bare step not next to a bare end, it is free, and A′ for |y| gives its allowed d. The rests without one are (–, 0, 0 0) 1^j (–, 0, 0 0), at most nine for each size; they are followed one by one. Beginnings of more than 25 nodes that are free count only through size, sides, last two letters and the parity of the number of steps.

**Cross-checks.**
* At 28 to 43 nodes the counts agree with referee A's where that report gives them: 67.0 million allowed demands at 28 to 37, and 16,506 and 23,577 left at 42 and 43. At the other sizes the lists of left-over demands differ, as they depend on how hard the tables were searched; every list is settled completely.
* 44 nodes, all 15,732,546 words listed (349,783,345 allowed demands): one cut settles each, as the walk says. 107 million demands of random full words at 44 to 85 nodes: 666 without a cut, all in F.
* *The text of §5, read literally by a program* ([`recipe.py`](check_aprime/recipe.py)): it makes the cut the text names and tests every inequality and both parities. 389,607 demands at 66 to 600 nodes, among them all words with at most two bare steps at 66 to 78 nodes; every branch occurs; 0 failures.
* *Carried out* ([`carry.cpp`](check_aprime/carry.cpp)): 45,646 of these demands at 66 to 95 nodes labelled along these cuts and tested from the definition: 45,646 right, 0 wrong.

## 7. What differs from the sources

* **Case 2 is new.** SUM.md and BASE.md take an end piece of 58 or, beyond 900 nodes, 750 nodes, and need runs to 900 or 950 nodes; BASE.md's estimate had 3 to spare, not 5 (found by referee A). Here the end piece is short and comes from the Tail Lemma, and x gets its room from the choice of side for z. So no run beyond 65 nodes is needed, and T4 (a run 0 0 at the cut) cannot occur, since d ≥ 1.
* **T2 disappears from Case 1** by taking the *last* step with G_x ≤ q, see (∗). The sources allow either of two steps.
* **"No 0 0 0"** is in the statement (referee A), and the parity rule is stated in one place (§2), in referee A's form, with the last extreme place included.
* **Family F:** all three texts have the same cut, with the last step on place 2. The referee's argument leaned on an end piece of 58 or 59 nodes for short tails; that is not needed. The helpers are three families instead of five, and only C and Z need the lower threshold.
* 25 to 27 nodes: the formula gives 5 where the statement has 4; (M1) and (M2) are used with the formula only.
* *A slip of my own, repaired before the final run:* the first version of the walk merged beginnings that differ in the parity of the number of steps. The corrected walk gives the same list.

**Credit.** Statement, the cut on side G, and the threshold: first writer. T4, "no 0 0 0", the parity rule: referee A. Joining rule: Kotzig 1973. Zigzag and α-labellings: Rosa 1967. Parity count: Brinkmann et al. 2012, in another form. No new literature search was made.

## 8. Lead: the far end takes every place

> **Statement N.** *Let w be a word without 0 0 0 with n ≥ 18 nodes. Then its last step takes every place of its side in α-labellings (the first step is left free), except: if w = 0 1^k, where the last step is the only two-node, it takes exactly the even places.*

*Helm note:* referee A has since passed this section and covered its base, 18 to 94 nodes, with a program of its own ([`base_A.md`](../../tools/meet/referee/base_A.md) §8); entered as **Proved** in README §42. Status when written: complete argument, one reader (me), one program: **Conjecture** until it is refereed. This is the first of the two assumptions of SUM.md §4 ("an end takes every place"), which referee A had tested on random words.

*Base:* 18 to 26 nodes from the tables and search ([`ends.cpp`](check_aprime/ends.cpp)), 27 to 94 by the walk (run to 107): nothing open.

*From 95 nodes on, by hand,* given A′ for one piece. Turn inside out if needed, so that q ≥ h = G − 1 − q. (For w = 0 1^k this keeps q even, as its G is odd.) Since G ≥ (n − 1)/3, G ≥ 32 and q ≥ 16; so G_x ≥ 15 and |x| ≥ 22. x is now asked only for "z at depth d": Statement N for fewer nodes. It allows every d, extreme or not, unless x = 0 1^k; then it picks. Make the main cut.

*y has at least 26 nodes.* y backwards is asked for (c, d), d ≥ μ(|y|), kind A. The number of d is q − c − μ(|y|). The size of y is bounded by its nodes on G, as every edge has one end there:
* c = 0: G_y = h + 1, |y| ≤ 3h + 4, and q − μ(|y|) ≥ h + 3 − (24h + 32)/25 > 1.
* c = 1: G_y = h + 2, and one of these nodes is the leaf of u, so |y| ≤ 3h + 5. The number is at least 2 if q ≥ h + 1, or if q = h ≥ 16. If q = h ≤ 15, then G ≤ 31, but G ≥ 32.

So there are always two values. Parity as in §2: T1 does not arise, T2 is impossible by (∗), and both pieces pick the same parity except in T3: w = 0 1^m 0 0. There cut one step earlier: |y′| = 2h + 4, h ≥ 12, and at least q − 2 − μ(|y′|) ≥ 2 values remain.

*y has at most 25 nodes.* Case 2 as in §5.2, with N for x; only T2 and T3 arise, and two steps earlier cures both. ∎

The text was read literally by a program ([`recipe_ends.py`](check_aprime/recipe_ends.py)): 70,085 demands at 95 to 300 nodes, 0 failures.

**What is still missing for Conjecture H** is the statement for a node *inside* a piece. With v always at the end of a piece, A′ and N reach only part of the pairs (referee A: about a quarter missing). I did not get further on that.

## 9. Commands

```sh
cd notes/proofs/check_aprime && sh run.sh      # all rows of section 6 and the checks of section 8, some with smaller samples than quoted; about 10 minutes on 4 cores
```

The tables of pieces take 20 seconds to rebuild, so nothing is in the scratch store.
