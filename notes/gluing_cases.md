# Gluing at 0: two rules that make a labelling of T∨S (1 January 2027 UTC)

**Result.** Two rules turn a labelling of T and one of S into a labelling of T∨S with 0 still on the root. Both hold at every size, with short arguments (unrefereed). They give infinitely many first cases, but **not** yet one fixed S beyond an edge for *every* T. What is missing is now a statement about T alone.

**Rule 1, pushing.** Let **Z_k(T)** count the numberings of T with the root on −k, the other m nodes on 1, …, m, and all lengths 1, …, m. So Z_0 = Z. Let S have an α-labelling with 0 on the root and its low numbers 0, …, k. Then S goes outside, T goes inside:

> Z(T∨S) ≥ Σ_k a_k(S) · Z_k(T), where a_k(S) counts those α-labellings of S.

*For example:* if T has a labelling with the root on −1, then a leg of 2 nodes and a leg of 3 nodes can both be hung on T.

**Rule 2, exchange.** If a labelling with 0 on the root has leaves of the root on q, 2q, …, sq, those s leaves can be replaced by any S with s edges and Z(S) ≥ 1.

> So for **any** T and S with Z ≥ 1 (m and s edges), Z(T∨S∨j leaves) ≥ 1 for every j ≥ ms − max(m, s).

**The statement about T alone** (**Observation**, all rooted trees to 13 nodes): *if Z(T) ≥ 1 and T is not a star rooted at its centre, then Z_k(T) ≥ 1 for some k ≥ 1.* By rule 1 it would say: on every such T some leg can be hung, of 2k or of 2k+1 nodes.

![a tree with its root on −1, the same tree with a leg of 3 nodes, both linear diagrams, and how often the rules give a leg of 2](../figures/gluing_cases.png)

| what | status |
|---|---|
| **1.** Pushing | argument, unrefereed; no failure on all pairs glued to 13 nodes; 36,885 built labellings verified |
| **2.** Exchange, and gluing with enough leaves at the root | argument, unrefereed; 19,600 built labellings verified |
| **3.** T has one limb and Z(T) ≥ 1: legs of 2m−2 and of 2m−1 nodes can be hung (m ≥ 2 edges) | argument, unrefereed |
| **4.** Fixed S with s edges and Z(S) ≥ 1: it can be hung on every T with Z(T) ≥ 1 in which fewer than ⌊(m+s)/s⌋/s edges are not leaves at the root | argument, unrefereed |
| **5.** Some Z_k ≥ 1 with k ≥ 1, unless T is a star at its centre | **Observation**, to 13 nodes (second program to 9) |
| **6.** Z_1(T) ≥ 1 whenever it fits (k ≤ m − q, q limbs) | **Fails**, smallest: planted star with 2 leaves (4 nodes). Rare: 6 of 1,841 at 11 nodes, 73 of 4,765 at 12 |
| **7.** Parity rule: all nodes but the root of odd degree, q and k odd, then Z_k = 0 | argument, unrefereed |
| **8.** Rules 1 and 2, with the one-node move of section 3, settle the leg of 2 for every T with Z(T) ≥ 1 | **Fails**, smallest: the planted star with 2 leaves (4 nodes). With rule 2 applied in full ([referee A](../tools/meet/referee/gluing_rules_A.md)) none is left over at 11 nodes and 3 at 12 |

---

## 1. Pushing

Let S have s edges, low numbers 0, …, k, high numbers k+1, …, s, every edge joining low to high, root on 0. Let T have m edges and be numbered as in Z_k.
* Low numbers of S stay. High numbers of S go up by m. Its lengths become m+1, …, m+s.
* All of T goes up by k. Its root goes from −k to 0, the other nodes to k+1, …, k+m. Its lengths stay 1, …, m.

All numbers 0, …, m+s and all lengths are used once. The k and both labellings can be read off the result, so different pairs give different labellings. ∎

*Legs.* The zigzag 0, s, 1, s−1, … is an α-labelling of a leg of s nodes with k = ⌊s/2⌋. So **Z(T∨leg of 2k) and Z(T∨leg of 2k+1) are both at least Z_k(T)**. With k = 1 there are infinitely many S: the root with any number of leaves and one more neighbour h, where h has a neighbour that carries any number of leaves.

*When can k work?* The q neighbours of the root need numbers at most m − k, so k ≤ m − q.

*One limb (item 3).* Let T be a root joined to r, and R the rest. Then Z_k(T) counts the graceful labellings of R with r on m − 1 − k (numbers from 0). Turning over gives Z_(m−1−k) = Z_k. So Z_(m−1)(T) = Z(T). For one limb, "which k work" is therefore the known question "which numbers can r have" ([side](../GLOSSARY.md#side)).

*The zero factor.* Z(T) ≥ 1 is not needed, only some Z_k(T) ≥ 1. The smallest exception D(2,1) has Z_1 ≥ 1, so legs of 2 and 3 nodes can be hung on it. But D(4,1) has Z_k = 0 for every k, and so do all D(a,b) with 11 edges except D(7,2) (`dstar.py`).

## 2. Exchange

Scale a labelling of S by q: numbers 0, q, …, sq, lengths q, …, sq. Leaves of the root on q, …, sq use the same numbers and the same lengths. So one can stand for the other. ∎ The smallest case: leaves on q and 2q against the leg 2q, q.

*Enough leaves.* Keep T on 0, …, m and take q = m+1. Up to s(m+1) there are (s−1)m numbers left: give them to leaves of the root. More leaves can always be added on top. With T and S exchanged: (m−1)s. ∎ Theorem 13 of the [README](../README.md) is a relative: many copies of S in place of leaves. That some number of leaves always does it is known, for any tree and any node and with no condition on Z: [Superdock](https://arxiv.org/abs/1403.1564), Corollary 5.10 (no bound stated). What is added here is the bound on j.

*Fixed S (item 4).* Here Z(S) ≥ 1, for the exchange. Add s leaves on m+1, …, m+s. Call a number missing if no leaf of the root has it. Each missing number spoils at most s values of q, and q runs to ⌊(m+s)/s⌋. So some q is left. Exchange; as many leaves remain as T had. ∎

## 3. The nearest labellings (leg of 2)

For all T to 8 nodes and each labelling with 0 on the root, the nearest labelling of T∨leg usually changes **one** number of T (6,106 of 9,272 labellings at 8 nodes; never more than 4). The usual change is one move:

> the node on the middle number x goes to the free top number y, and the leg takes p and x. (m even: x = m/2+1, y = m+1, p = m+2. m odd: x = (m+1)/2, y = m+2, p = m+1.)

It is right exactly when that node is next to the root and its other neighbours keep their set of lengths, for example when it is a leaf, or when they are symmetric about (x+y)/2. With a leaf this is rule 2 with q = x. Without leaves at the root no rule with few cases showed up.

## 4. What the rules reach

* **Leg of 2, T to 11 nodes.** Pushing alone: 1,831 of 1,837 at 11 nodes. With exchange and the one-node move of section 3, and rule 2 applied to any labelling of T with two more leaves ([referee A](../tools/meet/referee/gluing_rules_A.md)), the numbers left over at 4 to 12 nodes are 1, 0, 1, 1, 1, 3, 5, 0, 3. The three at 12 nodes are planted (the root has one neighbour c); under c: a leaf and a node with 8 leaves, or three leaves and a node with 6 leaves, or 10 leaves. (`cover.cpp` uses rule 2 in one restricted way only, so its own left-over list is longer.)
* **Any pair with Z(T), Z(S) ≥ 1, to 13 nodes.** Pushing one way or the other gives a labelling for 16,111 of 17,094 pairs at 13 nodes, and already the whole product Z(T)·Z(S) for 11,525. This leans on small size: one of two small trees nearly always has an α-labelling with 0 on the root. It should fall as both parts grow.

*Parity (item 7).* Over the edges, the sum of the two end numbers has the parity of the length. So Σ degree·number ≡ m(m+1)/2. If all nodes but the root have odd degree, the left side is m(m+1)/2 − qk. So qk is even. ∎ It explains 9 of the 11 zeros at k = 1 at 8 nodes, and none at 7 or 9.

## 5. What is missing

* **Item 5, for all sizes.** With rule 1 it gives "some leg can always be hung". For one limb it is item 3. For two or more limbs I have no argument: lowering the root lengthens only its own edges, and the other edges must make up for it.
* **For the gluing inequality itself** rule 1 needs S to have an α-labelling. If neither part has one, both labellings have to change, and nothing here helps.

## Guess and result

1. Pushing settles nearly all T for legs of 2 or 3, exceptions of divisor type: right on "nearly all", half right on the exceptions (parity at even n as well). 2. No rule with few cases near T's own labelling: wrong when the root has a leaf on the middle number. 3. No proof for every T: right.

## Words

| handle | plain meaning | example |
|---|---|---|
| T∨S | T and S with their roots made one node | picture, top right |
| limb, q | a branch at the root; how many there are | 2 in the picture |
| Z_k(T) | labellings with the root on −k, the rest on 1, …, m | picture, left: k = 1 |
| a_k(S) | α-labellings of S with 0 on the root and low numbers 0, …, k | leg of 3: 0, 3, 1, 2, so k = 1 |
| planted | the root has one neighbour | |
| D(a,b) | root joined to the middles of two stars with a and b leaves | |

## Literature (one search, summaries)

Gluing with enough leaves at a node: [Superdock](https://arxiv.org/abs/1403.1564) §5.2, Corollary 5.10 (existence, no bound). Gluing with an α-part is Huang, Kotzig and Rosa 1982 (Lemma 2.1); there the glued node need not keep 0. Pushing is the same idea of an α-part outside and the other part in its gap, with the root kept on 0 and a different demand on T. Nearest found: a [2026 paper on spiders](https://arxiv.org/abs/2605.14295) joins a node u to the end of a path when u's number meets a bound (summary only). Chung and Hwang 1981 is unread.

## Programs ([`src/glue/cases`](../src/glue/cases), `sh run.sh DIR`, about 3 minutes)

`low.cpp` (Z_k), `pairs.cpp` (items 1 and 5), `cover.cpp` (items 6 and 8), `check.py` (second program, other search: items 5, 6, 7 to 9 nodes, and every built labelling), `near.py` (section 3), `dstar.py` (two stars). Figure: `src/figs/gluing_cases.py`.
