# Nearly graceful with error (log n)², unless some node has many heavy branches (reader B, 31 Dec 2026)

**Theorem.** Root a tree on n nodes anywhere and take a whole number h with 2 ≤ h ≤ n. Call a child **heavy** if it has at least h nodes below it (itself included),
and let d be the largest number of heavy children of any one node. Then the nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within d·log₂ n + 56·h·(log₂ n + 2)² of k.**

A node may carry any number of branches with fewer than h nodes. By hand; the one tool, a rounding lemma, is proved below.

**What follows.**
* If every node has at most d children that are not leaves (h = 2), d fixed, the error is of order (log n)². The same holds for any tree in which, for a fixed h, no node has more than d heavy children.
* If a large tree's best error is above n^a·(log₂ n)³ (a < ½ fixed), then under every root some node has more than n^a children, each with at least n^a nodes below it.
  (Take h = ⌈n^a⌉: if no node did, the error would be at most n^a log₂ n + 56(n^a+1)(log₂ n+2)².)
* For **every** tree this gives nothing new: h = √n gives √n up to logarithms, weaker than [4√n](every_tree_B_31dec.md). The constant is large: for h = 2, d = 2 the bound drops below 4√n only from about n = 2³⁰.

**Reader B's check:** passed. Sections 1–4 of [`EVEN_BRANCHES.md`](../../src/blurred/EVEN_BRANCHES.md) are correct, with [referee A](../../tools/meet/referee/even_A.md)'s three repairs, which are written in here.
**New here:** one logarithm less and a smaller constant (was 176h(log₂ n+2)³): the rounding is done once, with a choice among many options per branch, instead of in log n rounds of halving, and the size classes are not needed.
The times also have a closed formula. The idea (contacts at a constant rate over all the remaining time) is the writer's and the helm's. No status is set here.

![A tree of 14 nodes, h = 3, and its linear diagram](../../figures/even_branches_B.png)

*A real case ([script](../../src/figs/even_branches_B.py), numbered by the check program): the k-th shortest edge has length within 1 of k.*

## 0. What is being proved

Write N(t) for the number of edges longer than t and e(t) = N(t) − (n−1−t); a graceful numbering has e = 0. **If |e(t)| ≤ F for all t, the k-th shortest length ℓ_k is within F of k:** t − e(t) edges have length at most t,
so at t = k+F there are at least k of them (if k+F ≥ n−1 there is nothing to show), and at t = k−F−1 ≥ 0 at most k−1. ∎

## 1. Spine, order, times

A node with at least h nodes below it is a **spine** node; the spine contains the root and the parent of each of its nodes. A child of a spine node v outside the spine, with all below it, is a **light branch** at v (fewer than h nodes).
Its node next to v is the **contact**. Every other node is in exactly one light branch.

**Order.** List the spine v₀, …, v_{S−1} depth first from the root, the heavy children of a node in increasing order of the number of nodes below them.

**Frontier lemma.** *After any v_r, the number of spine edges joining listed to unlisted nodes is at most D = d·log_{d+1}(2n/h) ≤ d·log₂ n (D = 0 if d = 0).* Proof. Write z(u) for the number of nodes below u, itself included.
Unlisted spine children of listed nodes hang at nodes u on the path from the root to v_r; let there be m_u of them at u. If u ≠ v_r and w is the next node of the path, they come after w in the order, so each is at least as big as w, and z(u) ≥ (m_u+1)·z(w).
So the product of the (m_u+1) over u ≠ v_r is at most n/z(v_r). At v_r, z(v_r) ≥ max(h, m h+1) ≥ h(m+1)/2 with m = m_{v_r}. So the whole product is at most 2n/h.
As log(m+1) is concave, m ≤ d·log(m+1)/log(d+1) for 0 ≤ m ≤ d. Add. ∎ (And 2n/h ≤ n.)

**Times.** Let m_i be the number of nodes in all light branches at v_i, and N_i = Σ_{j≥i} (1+m_j) (N₀ = n, N_S = 0). Set

  s₀ = 0,  n − s_{i+1} = (n − s_i)·N_{i+1}/(N_{i+1}+1)  for i < S−1.

Then **n − s_i ≥ N_i ≥ 1**: by induction, since N_i ≥ N_{i+1}+1. Put ρ_i = Σ_{j≤i} m_j/(n−s_j) and s_S = n.

**Lemma.** *1 − ρ_i = (N_i − m_i)/(n − s_i).* Proof by induction. i = 0: 1 − m₀/n = (n−m₀)/n. Step: N_i − m_i = 1 + N_{i+1}, so the formula for the times says (n−s_{i+1}) = (n−s_i) − (n−s_i)/(N_i−m_i) = (n−s_i) − 1/(1−ρ_i),
that is s_{i+1} − s_i = 1/(1−ρ_i), and (1−ρ_i)(n−s_{i+1}) = (1−ρ_i)(n−s_i) − 1 = N_i − m_i − 1 = N_{i+1}. Subtracting m_{i+1}/(n−s_{i+1}) gives the formula at i+1. ∎

So 0 < 1−ρ_i ≤ 1 for all i, and, with i = S−1 (where N − m = 1), **Σ_v m_v/(n−s_v) = 1 − 1/(n−s_{S−1}) ≤ 1.** (1)

## 2. The plan

On [s_i, s_{i+1}) the **spine speed** is σ = 1−ρ_i and the **light speed** is ρ = ρ_i. The walked spine W(y) = ∫₀^y σ passes from i to i+1 on this interval (i < S−1), and on the last interval s_{S−1} to n it grows by (1−ρ_{S−1})(n−s_{S−1}) = 1.
So W(n) = S. ρ stays below 1 to the end; it does not become 1.

**Colours.** Spine nodes are **low** or **high** by the parity of their depth. The unit of walked spine from i to i+1 has the colour of v_i.
In a light branch at v let a nodes have the contact's colour (bipartition of the branch) and b the other. Each branch has a **tag** uniform on (s_v, n); its contact goes low with chance π(tag) and high otherwise, and the other colour class goes to the other end.

**π.** On [s_i, s_{i+1}), let A = Σ a/(n−s_v) and B = Σ b/(n−s_v) over the branches at v₀..v_i, so A+B = ρ. Let σ_L be σ if v_i is low and 0 if not, σ_H = σ − σ_L. Put
**π = (σ_L + B)/(σ_L + σ_H + 2B)**, a number in [0,1] (the denominator is at least σ > 0). It solves σ_L + πA + (1−π)B = π, as σ+A+B = 1. So if P(y) = ∫₀^y π and Q(y) = y − P(y),
then P is the amount of low nodes by time y (walked and light), Q that of high ones, and P + Q = y. All of W, the light amount ∫ρ = y − W, P and Q are piecewise linear, nondecreasing, with slopes at most 1.

**Planned length** of a contact edge with tag y: the spine node v (time s) has planned number P(s) if low, n−Q(s) if high; the contact has P(y) if low, n−Q(y) if high; λ(y) is the difference. It lies in [0, n−s] and changes at speed at most 1 in y.

**Evenness.** *λ is uniformly distributed on [0, n−s].* Say v is low. Low contacts have λ = P(y) − P(s), and since they occur with density dP/(n−s), they are spread with density 1/(n−s) over [0, P(n)−P(s)].
High contacts have λ = n − P(s) − Q(y), with density dQ/(n−s): density 1/(n−s) over [n−P(s)−Q(n), n−P(s)−Q(s)] = [P(n)−P(s), n−s], using P(n)+Q(n) = n and P(s)+Q(s) = s. The two stretches fit. v high: exchange P and Q. ∎

**The fluid counts.** ℓ_v branches hang at v, ℓ in all. Γ(y) = Σ_v ℓ_v·((y−s_v)⁺/(n−s_v)) (y ≤ n) counts contacts with tag below y; Λ(u) counts contact edges with planned length below u.
By evenness Λ(u) = Σ_v ℓ_v·min(u/(n−s_v), 1) for u ≥ 0. By (1) and ℓ_v ≤ m_v, both grow at speed at most 1.

## 3. Rounding

**Lemma (a choice per item; the Beck–Fiala method).** *Item i has options k with weights x_{ik} ≥ 0 summing to 1, and each option has a vector a_{ik} with Σ_r |a_{ik,r}| ≤ B. Then one option per item can be chosen so that in every row r the sum of the chosen vectors
differs from Σ x_{ik} a_{ik,r} by at most 2B.*
*Proof.* A variable x_{ik} is floating while strictly between 0 and 1; there are F of them. An item with a floating variable has at least two, so there are at most F/2 such items. Call a row active while Σ|a_{ik,r}| over floating variables exceeds 2B.
Those sums add up to at most BF, so fewer than F/2 rows are active. So the equations "item sums stay 1" and "active rows stay put" are fewer than F, and the floating variables can be moved along a line keeping them, until one more reaches 0 or 1.
Repeat until none floats. A row keeps its starting value while active; from then on each floating variable changes by at most 1, so the row changes by at most 2B. ∎

**Use.** Cut time into cells [c, c+1), c = 0..n−1. The options of a branch at v are (cell, colour), weighted by the chance that its tag falls in the cell and its contact gets that colour. The option has one **representative tag** τ = max(c, s_v), which lies in the cell
whenever the weight is positive, and with it a length λ* = λ(τ) for that colour; |λ* − λ(y)| ≤ 1 for every tag y in the cell. Each option puts four point masses, each at most 1:

| row family | where | mass |
|---|---|---|
| nodes of light branches, divided by h | at c | (a+b)/h |
| low ones among them, divided by h | at c | a/h or b/h |
| contacts | at c | 1 |
| contact edges, by length | at ⌊λ*⌋ (a cell from 0 to n) | 1 |

Let M be the number of binary digits of n, so n < 2^M and M ≤ log₂ n + 1. The rows are the dyadic intervals [j2^β, (j+1)2^β) of [0, 2^M), β = 0..M, for each family. A point lies in one interval of each level, so B = 4(M+1), and each row is off by at most 8(M+1).
A stretch [0,u), u whole and at most 2^M, is at most M such intervals (the binary digits of u; one if u = 2^M). So **every prefix count is within E = 8M(M+1) ≤ 8(log₂ n+2)² of its expected value.**

For the first three families the expected value at [0,u) is exactly the fluid amount at u (cells are cells of the true tag). For the fourth, λ* < u implies λ < u+1, and λ < u−1 implies λ* < u, so the expected value is within 1 of Λ(u).

## 4. The numbering and its error

**Numbering.** Items are the spine nodes (at s_i) and the light branches (at their τ). Sort by time; ties: spine nodes first, in their order. Run through the list. A spine node takes the next free number at its end (low: 0, 1, …; high: n−1, n−2, …).
A light branch is placed whole, contact first and parents before children, each colour class at its end. As τ ≥ s_v, a branch comes after its spine node. The **real time** of a node is the number of nodes placed before it.

**Real against plan.** Let δ = hE + 2. *A node of an item at time τ has real time within δ of τ; the number of low nodes placed before it is within δ of P(τ), of high nodes within 2δ of Q(τ).*
*Proof.* Count light nodes in items with time < y, or ≤ y. Both include all branches of cells below ⌊y⌋ and no branch of a cell above ⌊y⌋. So by section 3 the count is within hE + 1 of ∫₀^y ρ. The spine nodes with s_i < y, or ≤ y, number between W(y) and W(y)+1.
So the number of nodes in items before y (or up to y) lies in [y − δ, y + δ]. The same holds for low nodes against P(y): light ones within hE+1, spine ones between the walked low spine and that plus 1. A node of an item at τ has, before it, at least what the items before τ have and at most what the items up to τ have.
High = all − low. ∎

**Contact edges.** By the last statement, the difference of the two numbers of a contact edge is within 4δ + 1 of λ* (checking the four colour cases; the largest, 4δ, is both ends high, and the 1 is the gap between n and n−1).
With section 3: the number of contact edges longer than t is within E + 4δ + 3 of Φ(t) = ℓ − Λ(t).

**Counting.** Fix t and let K = n−1−t. Let C_K be the number of contacts with real time ≤ K. Every other non-root edge (spine edges, edges inside branches) joins a low and a high node; let the parent have real time i and the child k > i.
Its length is n−1 − (low numbers used before the low end) − (high numbers used before the high end), and that sum lies in [i, k−1]. So the edge is **longer than t if k ≤ K, and not if i ≥ K**; it is open if i < K < k.
The nodes of real times 1..K, K of them, are C_K contacts and K − C_K nodes whose parent edge is of this other kind. Hence exactly

  e(t) = O + (contact edges longer than t) − C_K,

where O counts the open edges of the other kind that are longer than t. Open spine edges number at most D (the spine nodes placed so far are a first part of the order); inside branches at most h−2, as only one branch is half placed. So 0 ≤ O ≤ D + h − 2.

**C_K.** Contacts with τ ≤ K−δ have real time ≤ K; those with real time ≤ K have τ ≤ K+δ. By section 3 and speed at most 1, C_K is within E + δ + 1 of Γ(K).

**The two plans agree.** Φ(t) = Σ_v ℓ_v (1 − t/(n−s_v))⁺ = Γ(n−t) = Γ(K+1), and 0 ≤ Γ(K+1) − Γ(K) ≤ 1.

Adding, e(t) = O + [contacts longer than t − Φ(t)] + [Γ(K+1) − Γ(K)] − [C_K − Γ(K)], so

  −(2E + 5δ + 4) ≤ e(t) ≤ D + h + 2E + 5δ + 3.

With δ = hE+2: |e(t)| ≤ D + h + 2E + 5hE + 14 ≤ D + 7hE (as E ≥ 48, h ≥ 2) ≤ **d·log₂ n + 56·h·(log₂ n + 2)².** With section 0 this is the theorem. ∎

## 5. Remark: hubs in pairs (no claim)

EVEN_BRANCHES section 6 gives an explicit α-labelling of a path of hubs A₁B₁A₂B₂… with c_j legs of 2 nodes at both A_j and B_j. **This family is in print:** [Ghosh, arXiv:1306.2932](https://arxiv.org/abs/1306.2932), Corollary 4.14 (pairwise trivially balanced lobsters have α-labellings; Definitions 4.7, 4.11, 4.13 read, proof not).
It also follows from classical joining of α-trees, as referee A says. Nothing is claimed for it, and nothing above uses it. Leads 2 and 3 of that page were not read for this check.

## 6. Checks

[`run.sh`](check_even_B/run.sh) (about 75 s; [output](check_even_B/run.out)), written from sections 1–4 of this page before reading the writer's or the referee's programs. Since E is larger than any testable tree, every inequality is checked with the **measured** rounding error in place of E.

| what | result |
|---|---|
| all rooted parent lists to 7 nodes, every h, three ways of choosing (first option, last, random): 15,117 numberings | times, spine speed, P+Q = y, δ, contact lengths, the identity for e(t), frontier, X and C_K, final bound: no failure |
| paths, stars, paths of hubs, binary, broom and random trees, 30 to 200 nodes: 252 numberings; evenness re-integrated on a sample | no failure |
| the lemma alone, 300 random instances where rows really are held | worst deviation 0.88 of 2B |
| controls: π = ½; spine walked at speed 1; largest child first; rounding error taken as 0 | each breaks the step it should |

**Cannot be tested at the proof's constants:** the final bound is larger than n, and at these sizes no row is ever active inside the construction, so the runs test the plan and the bookkeeping, not that the rounding tames a large tree. No step rests on the programs.

## 7. Prior work

Rounding: Beck and Fiala 1981; with a choice among several options per item, Karp, Leighton, Rivest, Thompson, Vazirani and Vazirani, *Global wire routing*, Algorithmica 2 (1987), recalled, statement **not read**. Nearest results on the line:
[Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) ((1−ε)n distinct lengths on every large tree, no rate) and [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) (degrees up to order n/log n, numbers up to (1+γ)n);
see [`lit_nearly_31dec.md`](../lit_nearly_31dec.md). No statement of the theorem's form was found in what the notebook has read.

## Words

| word | plain meaning | in the figure |
|---|---|---|
| heavy child | a child with at least h nodes below it, itself included | the two black children |
| spine | the nodes with at least h nodes below them | three black nodes: 0, 13, 1 |
| light branch, contact | what hangs at a spine node with fewer than h nodes; its node next to the spine | one colour each; contact of the blue one is 11 |
| time, tag | how many numbers are used, 0 to n; the planned moment of a branch | |
| low, high | numbered from the bottom, from the top | node 0 low, node 13 high |
| planned length | difference of the two numbers if everything went as planned, fractions allowed | |
| error e(t) | edges longer than t, minus the n−1−t of a graceful numbering | |
