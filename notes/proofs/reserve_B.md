# The reserve, reader B's version (1 Jan 2027 UTC)

**A share of the windows, numbers and lengths, set aside at random, can absorb every late change exactly, as long as the changes are at most a fixed small share ρ of all; and the selection before it may leave a fixed share e of errors (Lemma R). Two entries of one piece meet with load at most C₃/H (Lemma P).** Why it matters: in the proof for large trees this is the last step, where "almost all nodes placed" becomes "all nodes placed, every length once". Both lemmas now have numbers in place of limits.

| | says | verdict |
|---|---|---|
| **1. Lemma R** (§§2 to 5) | the reserve, with ρ = e₀ = 10⁻¹⁵⁰θ²⁴ | **holds.** A complete written argument, by hand. It stands alone, given [Lemma Q](contacts_B.md#2-lemma-q) |
| **2. Lemma P** (§6) | pair loads at most 1152K₀²(5/(ωτ))⁴/H, for *any* laws with the properties L1 to L4 | **holds.** Stands alone |
| **3. The reading** (§7) | Folz's §14 gives L1 to L4; no "o(H)" of his §§14 to 16 needs a shrinking error | **no gap found**, as a reading of his text |

**No argument is changed** against the [first version](reserve.md) with [referee A's](../../tools/meet/referee/reserve_A.md) repairs; no constant either. The repairs of wording are in §10. So by the brief no further reader is needed; the status word is the helm's to set. All readers are AI; no mathematician has read it. No step is machine-only; the [programs](../../tools/meet/referee/check_reserve_B/) only test.

**Method and credit.** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§3, 4, 15.2 (read only, nothing run or copied), who builds on Montgomery, Dumas and Younso: designated entries, packets that give up one entry, the way to the centres, the signs, the rotation, the spread weights. From the [first version](reserve.md): every constant, one coin for a packet, halving steps near the centres, the bound that allows a fixed e. From [referee A](../../tools/meet/referee/reserve_A.md): R1 to R4, P1, P2, S1.

![one repair in a real tree and its linear diagram](../../figures/reserve.png)

*A real tree with 11 nodes ([script](../../src/figs/reserve.py)). Parents 10, 6, 5 wait for a leaf; planned were 10–7, 6–1, 5–3. Then the edge 9–4 takes the length 5, and 9 is left over. Parent 6 cannot get the length 9, and no regrouping with only one of the other two rows works. With both, 10–1, 6–3, 5–7 use the numbers 1, 3, 7 and the lengths 9, 3, 2 exactly.*

## 1. Words

| word | plain meaning | example |
|---|---|---|
| M, H, J | the free numbers are 0, …, M; H = M+1; J = {1, …, ⌊0.8M⌋} | |
| window row, leaf | (a, x): a the number of the parent, x of its leaf, length \|x−a\|; all ≥ 1 | 6–3 |
| window row, path | (a, x, y, b), lengths \|x−a\|, \|y−x\|, \|b−y\|, all numbers different | |
| k, h | numbers in a row (2 or 4); entries in a row: 3, namely a, x and the length, or 6, namely the *pair* (a, b), then x, y and three lengths | |
| A, P, D | the marked parents (or pairs), numbers, lengths | {10, 6, 5}, {1, 3, 7}, {9, 3, 2} |
| column | the place of an entry in its row; lengths are taken with sign: x−a, y−x, b−y | |
| centre, displacement | a fixed value for each column; how far an entry is from it | |
| designated | each ordinary row has one entry by which it may be *opened*: that entry is taken out, the others must be covered anew | |
| packet, port | a block of 6 or 12 rows; regrouped with others, it lets exactly one chosen entry, its port, come free | |
| use, object | an entry *as* designated in one column and sign, or *as* "the rest" | |
| active, idle | a packet whose coin says yes, or no | |

**Centres.** Leaf: a at 0.500M, x at 0.501M. Path: a, x, y, b at 0.500M, 0.501M, 0.503M, 0.499M, rounded down. In every path row of the reserve b−a = g, the difference of the two centres; g < 0, about −0.001M. The centres of the lengths are the differences.

**Potentials.** Let Z, X, Y be the displacements of a (and b), x, y. Give four points the potentials 0, Z, X, Y (three points 0, Z, X for leaves). The h displacements are the differences over all pairs of points: Z, X, Y, X−Z, Y−X, Z−Y. A list of h whole numbers *is a row* if it comes so from potentials.

Throughout K = ⌊M/(3·10⁷)⌋, q = 2⌊K/100⌋+1, so M/(1.8·10⁹) ≤ q ≤ M/(1.4·10⁹); j = 1 for leaves, 2 for paths, is the number of potentials left free when one entry is given. M is large.

---

# Statement 1: the reserve

## 2. Lemma R

> **Lemma R.** *Let 0 < γ ≤ 1, 0 < ξ ≤ 1/6, and fix the kind of window. Put*
>
> *θ = min(ξ/2, 10⁻²⁵γ), p₁ = 10⁻¹⁹θ, ρ = e₀ = 10⁻¹⁵⁰θ²⁴.*
>
> *For M large there are at most 20H independent choices and random marks A, P, D such that each mark looks at ≤ b₀ = 600 choices, each choice is looked at by ≤ b₀ marks, and:*
>
> 1. *All numbers in A (both ends of pairs) and P are different. For leaves A∩D = ∅. For paths all pairs have b−a = g, and at least 0.07M pairs are on offer. Each offered pair, each leaf parent in 1..M, each number (1..M for leaves, 0..M for paths) and each length in J is marked with chance at least p₁ and at most ξ; at most ξ also for all uses of one number as an end together.*
> 2. *Any k′ compatible marks hold together with chance at least p₁^k′. Compatible: different numbers, different lengths; and for leaves no integer that is asked to be in A and also in P or D. **For leaves one integer may be asked to be in P and in D.***
> 3. *There is a signed weight w on {0..M}^k with |w| ≤ γ/M^(k−1), whose sums over each single number and each single signed length are those of a weighting of window rows that gives each anchor, number and length exactly the chance of its mark.*
> 4. *There are rows (at most 6 objects each, at most 12H objects, pair load at most 500/M) and further counts for Lemma Q, such that for each selection with error e ≤ e₀ the following holds. Change each of A, P, D in at most ρM entries; numbers stay different and in range (1..M for leaves, 0..M for paths), lengths stay different and in J; new pairs (a, b) may have any different ends in [0.45M, 0.55M]. If then |P| = (k/2)|A|, |D| = (k−1)|A|, and the sum of D has the parity of the sum of all ends (leaves: of all numbers in A and P), then the changed sets are exactly the entries of disjoint window rows.*

*Why a fixed e is enough.* An error eH leaves at most 7eH marked entries uncovered. Each is repaired by opening a bounded number of rows. So the repair spends a fixed multiple of eH, and always has a fixed share of H to choose from. Exactness comes from regrouping, not from small errors.

*The two uses on the joined page.* (i) Item 2 is used for a node whose placed neighbour has number 0: then its number and the length of this edge are *the same integer*, for every choice. For leaves item 2 allows this (proof in §3.2); for paths numbers and lengths make separate choices, so it is allowed as well. (ii) At the finish each of A, P, D is changed in at most 2500δH entries; with δ ≤ ρ/10⁶ this is at most 0.0025ρH < ρM.

## 3. The marks: items 1 to 3

### 3.1 Packets

Leaf: V = (0, 1, 3), S = {1, 2, 3}, W = (0, 1, 5), all 6 permutations. Path: V = (0, 1, 3, 7), S = {1, 2, 3, 4, 6, 7}, W = (0, 2, 13, 18), the 12 even permutations. Write πV for V permuted, and index i for the difference in column i.

(V1) *In each column the differences of πV, over the permutations π, are the numbers ±s, s ∈ S, each once.* Exactly one π sends a given ordered pair of points to a given ordered pair (on four points, of the two completions one is even), and the differences of V are the numbers of S, each once.

(V2) *The products rWᵢ, r ∈ ±S, all i, are different.* W has the differences 1, 4, 5 or 2, 5, 11, 13, 16, 18. Leaf: 1, 2, 3; 4, 8, 12; 5, 10, 15. Path: 2, 4, 6, 8, 12, 14; 5, 10, 15, 20, 30, 35; 11, 22, 33, 44, 66, 77; 13, 26, 39, 52, 78, 91; 16, 32, 48, 64, 96, 112; 18, 36, 54, 72, 108, 126.

For a column i and |t| ≤ 6K the **packet** (i, t) has the rows d·πV−100K·W, where d = 100K·Wᵢ+t. By (V1) its entries in column c are r(100KWᵢ+t)−100KW_c, r ∈ ±S. For c = i, r = 1 this is t, the **port**.

* *All integers of all packets are different.* In one column the ranges for different (r, i) have centres at least 100K apart and reach at most 7·6K = 42K to either side; within one range the value gives t. All displacements are at most 126·100K+18·100K+42K = 14442K < 0.0005M. The centres of a, b, x, y are at least 0.001M apart (up to rounding), and so are the sizes 0.001M, 0.002M, 0.004M of the lengths' centres from each other and from 0. So columns do not meet and no length is 0. For leaves numbers (about 0.5M) and lengths (about 0.001M) do not meet.
* *One port from each column.* Let U be a row with entries t₁, …, t_h, |tᵢ| ≤ 6K, and take the h packets (i, tᵢ). Let U′ = U+100KW; its entries are dᵢ. In each column the packets have together the entries s·dᵢ, s ∈ ±S, i = 1..h, minus the constant 100KW_c. By (V1) the rows s·πU′−100KW, s ∈ S, all π, have the same entries: the differences of πU′ in column c run through all ±dᵢ. So the packets can be regrouped into these rows. One of them, s = 1 and π the identity, is U. **Leaving it out frees exactly the h ports.**

### 3.2 Ordinary rows and the offer

*Packets.* Each packet is active with chance θ, by its own coin. Each integer of an active packet has that use only.

*Ordinary rows.* For each **prescription** (i, t) of §3.3 take every admissible completion with weight θ/M^j. Its designated entry is (i, t), sign included.

* *Loads.* If the displacement of an entry moves with t, its rate is at least 1/15, and for given free potentials at most 20 values of t hit a given value (2 for halves, 15 for fifteenths, both parts of the rule). Otherwise it is a difference of two free potentials. So for one prescribed column an entry lies in at most max(20q², 1.7Mq) ordinary rows, and in at most 20q for leaves. Over 6 prescribed columns and at most 6 roles the load is at most 36·1.7·θ/(1.4·10⁹) < 10⁻⁶θ.
* *Designated entries.* At least half of the q^j completions are admissible (§3.3). So each prescription has designated load at least θq^j/(2M^j) ≥ θ/(2·(1.8·10⁹)²) ≥ **p₁**.
* *Pair loads.* Two entries in two given columns are two independent conditions on the potentials (two different edges on the points). Paths: for each of at most 6 prescribed columns and 6² pairs of roles one free parameter is left, at most 2M values, so at most 432M rows of weight θ/M². Leaves: a bounded number of rows of weight θ/M. At most 500θ/M.

*The offer.* Let p be the load of an entry from ordinary rows.

* *Path.* Each integer makes one choice as a number and one as a length; an integer meets at most one packet in each of the two roles. If the packet is idle, the integer offers itself as a supplied number with chance p/(chance of idle). For a pair (a, a+g) of load p both ends must offer, each with chance (p/p₀)^(1/2), where p₀ is the chance that the packets at *both* ends are idle, be they one packet or two. The offers at the two ends are independent, so the pair is marked from ordinary rows with chance p₀·(p/p₀) = p. The offers of one integer (as number, as first end, as second end) exclude each other; they add to less than 1, as p < 10⁻⁶.
* *Leaf.* An integer meets at most one packet. If it is idle, a fair coin decides whether the integer may be a parent; if not, it may be a number and, independently, a length. Each offer then has chance 2p/(chance of idle).
* *Uses.* One more choice splits an offered entry among its designated uses, one for each column and sign, and "the rest", in proportion to the loads. Each use is an object. A number has at most 3 uses, a pair 2, a length 7: at most 12H objects.

So the chance of each object **equals** its load, and the chance of a mark is (load from active packets)+(ordinary load) ≤ 2θ ≤ ξ.

*Who looks at what.* A mark or object looks at no more than two packets, two offers and one split. A packet has at most 12·7 = 84 integers. Each has at most 7 uses: as a number 3, and 2 for each of two pairs; as a length 7; for leaves 2, 2 and 3. So at most 588 ≤ b₀. Each integer has a bounded number of choices, fewer than 20H in all.

*Items 1, 2.* Every entry allowed in item 1 is prescribed, pairs for |Z| ≤ 0.04M, so it has p ≥ p₁. Given that all packets concerned are idle, offers at different integers are independent. The chance that all are idle is at least the product of the single chances, since idleness for one entry only helps the others. So compatible marks hold together with chance at least the product of their p's. *Number and length at one integer, leaves:* the joint chance is (idle)·½·(2p/idle)(2p′/idle) = 2pp′/idle ≥ pp′. *The same for paths:* two separate choices. ∎

### 3.3 The rule for completing a row

Given an entry (i, t), t is the potential of one point, the head, minus that of another, the tail. Put each remaining potential, independently, at most ⌊K/100⌋ away from

* **the middle**, tail+⌊t/2⌋, if the window is a leaf, or |t| ≤ 0.07M, or the column is the middle length Y−X;
* otherwise **one fifteenth** of the way from e to the other end (rounded down), where e is the end that is the point 0 or the point Z.

*Prescriptions:* all |t| ≤ 0.49M (pairs: |t| ≤ 0.04M); also the whole range of numbers in column X, of leaf parents, and of positive lengths in J in the sole or middle column. Never the length 0, nor for paths the signed length g.

**(R1)** *Every other displacement is at most max(K, 0.53|t|) in the first case, at most 0.934|t| in the second.* Halves give at most |t|/2+K/50+2; fifteenths at most 14|t|/15+K/50+2; here K ≥ 1000, and |t| > 0.07M in the second case.

**(R2)** *Ranges.* If Z is not given, |Z| ≤ 0.501M/15+K/50 or 0.035M+K/50; for the middle length |Z| ≤ K/50. So |Z| < 0.0352M, and a, b lie in [0.46M, 0.54M]. Other displacements of paths are at most 0.934·0.501M < 0.468M. For leaves they are at most 0.4M; the largest case is the length 0.8M, with numbers 0.1005M and 0.9005M, and a number given at an end of the range sends the other to about 0.25M or 0.75M. So numbers are in range, lengths in J, and **every new displacement is itself prescribed**, if the row is admissible.

**(R3)** *Admissible:* numbers different; lengths not 0 and different in size; for paths no signed length g; for leaves no number equal to the length. Each coincidence is one linear equation in the free potentials. *None holds for all their values:*

* Paths, 14 equations. Most entries vary with the free potentials. What does *not* vary is this. If x−a = ℓ is given, then x−b = ℓ−g. If b−y = ℓ is given, then y−a = g−ℓ. And if any one signed length is given as ℓ, the other two add to g−ℓ, so they are never opposite. All these are non-zero because ℓ ≠ 0 and ℓ ≠ g. If a number or the pair is given, all 14 vary.
* Leaves, at most 5 equations. Two can be independent of the free potential: "x = signed length" means a = 0, and "a = −(signed length)" means x = 0. Neither occurs, as numbers are ≥ 1.

So each equation excludes at most q^(j−1) completions: at most 14q of q², or 5 of q, and at least half are admissible for q ≥ 28. ∎

### 3.4 The weight w (item 3)

Let ν give each packet row weight θ and each ordinary row its weight. Its loads are the chances of the marks, at most 2θ. There are 2k−1 forms f: k numbers and k−1 signed lengths. In a row at most one number is within 0.005M of an end of {0..M}: then it is given, or the displacement of all others is at most 0.47M (paths) or 0.4M (leaves). Split ν into groups by which number this is, and at which end.

For a group and a form f let U_f be the average over shifts that leave f unchanged: the numbers not in f move independently by −K..K; the two of a length move together; a number near an end moves inward only, by 0..2K. In each case these are (2K+1)^(k−1) different shifts. The averages for different f commute, as in each group the shifts are fixed, and U_f keeps the sums over f. Put

> w = ν−Π_f(1−U_f)ν.

*Sums.* Put the factor 1−U_f last: it makes all sums over f zero. This holds for every f, so w has the sums of ν. *Size.* ν cancels. Every other term begins with some U_f, put last; its value at a point is an average over different points with one value of f, so at most 2θ/(2K+1)^(k−1). There are fewer than 2^(2k−1) ≤ 128 terms. So |w| ≤ 256θ·(3·10⁷/M)^(k−1) ≤ 10²⁵θ/M^(k−1) ≤ γ/M^(k−1). *Range.* At most 7 shifts of at most 2K lead nowhere out of {0..M}. ∎

## 4. Item 4: what the selection gives

*Rows for Lemma Q:* the ordinary rows with their objects: one designated use, the others "the rest". *Score:* 1 for each row. *Further counts:* the number of available objects; and for each situation of §5 in which one or two whole numbers must be chosen, the number of choices for which all marks asked for hold. A situation is given by a bounded number of integers of size O(M), so there are polynomially many counts. Each entry asked for varies with the numbers to be chosen, so one choice of the reserve enters O(M^(q′−1)) terms, q′ the number of numbers to be chosen.

Lemma Q as stated gives each such count an error e·H^(q′). Its page adds ([contacts](contacts_B.md), end of §2): "*each is within H^(q−1/3) of its mean (§3.4, last line of §3.5), so their error tends to 0 against H^q.*" With this each count is at least half its mean for H large. The weaker form is enough here too: every mean used below exceeds 10⁻¹²⁰θ²⁴H^(q′), far more than 2e₀H^(q′).

Let W be the total weight of the ordinary rows.

* *Uncovered.* At least W−eH rows are selected. Each has h objects and load equals chance, so the mean number of available objects is hW, and at most hW+eH are available. So at most (h+1)eH ≤ **7eH** available objects are in no selected row. Entries of active packets are all covered.
* *Bad.* A designated use is **bad** if it is uncovered or its row has been opened or destroyed; a port is bad if its packet has been used or destroyed. Each row has one designated use, each packet one port. A designated use and a port have a fixed column and sign. So a bad one spoils at most q^(j−1) completions of a given entry.

## 5. Item 4: the repair

Let m = ρM+eH. Destroy every selected row and active packet that holds an entry to be taken out. **Terminals** are the entries that must be covered and are not. One change gives at most 72 of them (a packet of 72 entries minus one, plus the new one). So

> T₀ ≤ 3ρM·72+7eH ≤ 216m.

At every moment *what must be covered = final rows + terminals + intact rows + intact packets*. Every step keeps this. Whole rows are added or removed, so the counts |P| = (k/2)|A|, |D| = (k−1)|A| and the parity hold for the terminals too.

**Basic step at a terminal (i, t).** Choose a completion by the rule in which each other entry u is designated, in its column and with its sign, on an intact selected row R_u. This row becomes final. Open the R_u: their other entries become terminals. The R_u are different, as each row has one designated entry. So one terminal is replaced by at most (h−1)² ≤ 25 new ones. Their sizes are at most max(K, f(f(|t|))), f as in (R1), since R_u was itself made by the rule from u.

*There is a choice* if at most qp₁⁵/8 designated uses are bad: at least ½·(q²/2)·p₁⁵ completions pass all tests, and each bad use spoils at most q. (Leaves: ½·(q/2)·p₁² completions, and each spoils 1.)

**Step 1: every terminal once.** Numbers in column X, lengths positive in the sole or middle column, leaf parents and pairs with gap g as they are.

* *A new pair with gap g* may have 0.04M < |Z| ≤ 0.05M. That is no prescription, but the rule is used all the same: as |Z| ≤ 0.07M, the others go to the middle, at most 0.03M, (R3) holds, and only the *other* five entries have to be designated.
* *A pair with another gap* is completed directly: x within 0.01M of 0.40M, y within 0.01M of 0.60M, and x, y, x−a, y−x, b−y designated on intact rows. The signed lengths lie in [−0.16M, −0.04M], [0.18M, 0.22M], [−0.16M, −0.04M], so none is 0 or g, and all displacements are prescribed. Of about 4·10⁻⁴M² choices a few lines are refused; a bad use spoils at most 0.02M+1.

Afterwards every pair has gap g. T₁ ≤ 25T₀. All terminals now come from rows made by the rule: displacements at most 0.468M.

**Step 2: columns and signs.** There are n = T₁/h anchors. Give the numbers and lengths anew to their columns, n to each, all lengths positive. Displacements stay below 0.49M. For a length column let E be (the sum of its signed lengths)−(the sum the numbers demand: heads minus tails). E = 0 in all length columns means that the sums of the displacements form a row. The sum of all E is (sum of lengths)−Σ(b−a), or −Σ(x−a) for leaves. By the parity condition it is even. An opened row, with its lengths in their own columns and signs, changes no E.

* *Two odd ones* (paths only). Open a row whose length in the third column is designated, lies in [0.02M, 0.03M], and has the parity opposite to g. There are 0.005M such values, each good with chance ≥ p₁. The three signed lengths add to g, so the other two have different parities. Put each, with its sign, into the other's column. Both E change by an odd number.
* *All even.* To remove E = 2w ≠ 0, cut w into at most 1+100|w|/M whole numbers v ≠ 0 of size at most 0.01M (up to rounding). For each open two rows with designated signed lengths r and v−r in this column, r ∈ [0.02M, 0.03M], and put these two lengths back with the opposite sign. E falls by 2v. As v ≠ 0 and the signs differ, r and v−r have different sizes, so the two uses are at different integers. All sizes are between 0.01M and 0.04M, never 0 or |g|. At least 0.009M values r, each good with chance ≥ p₁²; a bad use spoils at most 2.

Each |E| ≤ 1.5Mn (up to one exchange), so at most 75n+2 pieces per column. With 2 rows for a piece, paths end with at most 6n+6+36(75n+2) ≤ 2880n terminals, leaves with at most 3n+6(75n+2) ≤ 1440n: **T₂ ≤ 480T₁**. Now *all columns have the same count, and the sums of the displacements form a row.* Both facts survive every later step: what is taken from the terminals is one row, what is added are rows.

**Step 3: to the centres.** Basic steps in the assigned columns as long as |t| > K. By (R1) fifteen rounds lead from 0.49M to 0.07M, since 0.934³⁰ < 1/7, and twelve more to K, since 0.53²⁴·0.07M < K. For leaves 14 rounds suffice. So in all, at most

> T₃ := 1.5·10⁴⁴·m ≥ (25/24)·25²⁷·480·25·216·m

terminals ever appear. Every opened row leaves at least one terminal, so at most T₃ rows are opened.

**Step 4: borrowing ports.** For each remaining terminal, |t| ≤ K, take a completion by the rule whose other entries are ports of different intact active packets; by (R1) they are at most K. This row is final. Each column then has lent the same number s ≤ T₃ of ports, and their sums form a row, by subtraction. If s = 0, all is done. If 0 < s < 3 (this can happen for leaves only, as s ≥ 5 for paths), borrow three more rows of ports, with potentials at most K/3 in size; they are put back at the end.

**Step 5: the rotation.** It remains to free exactly the borrowed ports.

> **Lemma 3 (rotation).** *Let each of the h columns ask for s ≥ 3 different ports x₀, …, x_{s−1} of size at most K, the sums forming a row. Then the requests, and only they, can be freed with the help of h²s further ports of size at most 6K, all different. The choice is made by whole numbers chosen one after another, each of which decides at most 24 of the further ports (8 for leaves), each of the form ±u+const in this number u.*

*Proof.* Let S be the potentials of the sums, and for a column L = p−q (p, q points) write L(S) for its difference. Order the requests of each column so that x₀+…+x_{i−1} stays within 2K of i·L(S)/s: the deviations x−L(S)/s are at most 2K in size and add to 0, so always take one with sign opposite to the present error. Let Z₀, …, Z_{s−1} be vectors of potentials, 0 at the point 0, otherwise free whole numbers in [−K/10, K/10]; Z_s = Z₀. Put

> Fᵢ = ⌊iS/s⌋+Zᵢ, Tᵢ = L(Fᵢ)−(x₀+…+x_{i−1}), yᵢ = L(F_{i+1}−Fᵢ).

Then T_s = T₀ and T_{i+1}−Tᵢ = yᵢ−xᵢ.

1. Free the s rows of ports F_{i+1}−Fᵢ. In each column this frees y₀, …, y_{s−1}.
2. For each column L = p−q, with r, t the other points (no t for leaves), and each i, free the row with p−q = xᵢ, p−r = Tᵢ, p−t = −T_{i+1}. Raise p by yᵢ−xᵢ and make the new row final. It has p−q = yᵢ, p−r = T_{i+1}, p−t = −Tᵢ, and the other differences as before.

Over all i, step 2 uses y₀, …, y_{s−1}. In column p−r it frees T₀, …, T_{s−1} and uses T₁, …, T_s, the same list; in p−t likewise. So the net gain is x₀, …, x_{s−1}. Further ports: hs in step 1 and hs(h−1) in step 2, together h²s.

*Sizes.* |Tᵢ| ≤ 2K+0.2K+2, |yᵢ| ≤ 1.4K+2, the other differences at most |T|+|x| or |Tᵢ|+|T_{i+1}|: below 6K.

*Different.* In a column C the further ports have these forms in the Z's: C(Z_{i+1})−C(Zᵢ) for its own yᵢ; and for each other column L one of ±L(Zᵢ), ±L(Z_{i+1}), −L(Zᵢ)−L(Z_{i+1}), always the same kind for the pair (L, C). Different L are different edges on the points, and for s ≥ 3 the sets {i, i+1} (i+1 taken mod s) are different. So these forms are non-zero and differ from each other. Hence each coincidence, also with a request or a port used before, is one equation, which excludes at most one value of the last number in it.

*Count.* A coordinate of Zᵢ enters 3 columns L (2 for leaves). For each it enters yᵢ and y_{i−1}, and of the rows of step 2 three entries of row i and three of row i−1 (leaves: two of row i): 3·(2+6) = 24, or 2·(2+2) = 8. ∎

*Use.* All further ports must belong to intact active packets, which then are regrouped as in §3.1. Choose the coordinates one after another. At least half of θ²⁴·K/6 values u have all their ports active. Spoiled are:

* at most 24 values for each used or requested port and each destroyed packet, at most 42(s+3)+3m of them;
* at most 24² for coincidences between two ports of which u is the last number. One of them contains u, 24 choices. If it also contains a later number, the other must contain that number too, to cancel it: 24 choices. If not, the other contains u, or it is settled already and was counted above. The coefficient of u in the difference may be 2; still one value.

Together at most 1300(T₃+3) ≤ θ²⁴K/12. So there is always a choice. Put back the three extra rows, if any. Everything is covered exactly. ∎

**The size of ρ and e₀.** Bad uses and ports number at most 7m+7T₃ ≤ 2·10⁴⁵m at any time, and m ≤ 2.1·10⁻¹⁵⁰θ²⁴M. Needed is less than 5·10⁻¹⁰⁵θ²⁴M; there is

| where | room |
|---|---|
| basic steps | qp₁⁵/8 ≥ 6·10⁻¹⁰⁵θ⁵M |
| signs, direct pairs | more than 10⁻⁴²θ²M |
| step 4 | qθ⁵/8 |
| rotation | 10⁻¹²θ²⁴M, for T₃ |

**This proves Lemma R.** ∎

---

# Statement 2: pair loads inside a piece

## 6. Lemma P

*Setting.* There are at most 2H pieces, each with at most K₀ nodes and total weight 1, and 0 < ω, τ ≤ 1. The *nodes of reference* of a piece are its placed nodes, the two ends of an open path window counted as one. An *entry* of a piece is a number, a pair object, or a length used by it. The laws are to have these properties:

* **L1.** Before changes, and given one common shift e₀, each node has the number z+(own shift)−e₀. The own shifts are uniform on 0..R with R ≥ ωH, independent of each other and of all z.
* **L2.** Given e₀, windows are independent of each other and of the rest. The joint law of the numbers of a complete window is at most 3/2 times its law in L1. An open one has each anchor with chance at most 1/(τH).
* **L3.** A node may be given a *new* number: given all numbers before changes and all earlier new ones, each value has chance at most 5/H.
* **L4.** Each entry is one of: the number of a node of reference (a pair, or a pair object at a site, counts as this); the length of an edge between two of them; the length of a contact of one. No two edges join the same two nodes of reference, and each node of reference has at most one contact. Final numbers lie in 0..M.

> **Lemma P.** *Put B = 5/(ωτ). Let x ≠ y be two objects. Count only the rows in which x and y are used by two entries **other than** (the number of a node, the length of the same node's contact). Their load is at most **1152K₀²B⁴/H**. The pair load of a piece with an entry is at most 24K₀B²/H. The rows that use one number twice, or one length twice, weigh together at most 576K₀²B⁴.*

*Proof.* *s given nodes of reference have given final numbers with chance at most (β/H)^s, β = 2B ≥ 10.* A final number is a first number or a new one; a window may be complete or open. These chances **add**. Reveal first numbers, then new ones. For each node the sum is at most

> 3/(2ωH)+1/(τH)+5/H ≤ 7.5/(ωτH) ≤ β/H,

the first two by L1 and L2 (windows not asked about have total weight 1 given e₀), the last by L3. Multiply over the nodes.

A number or a contact length fixes one node (a contact length perhaps up to 2 values). An edge length fixes one end, up to 2 values, when the other is given. For two different entries of one piece let N₁, N₂ be their sets of nodes. By L4, and with the exception left out, N₁ ≠ N₂.

| N₁, N₂ | chance at most | how |
|---|---|---|
| two nodes | β²/H² | |
| {v}, {v, w} | 2β²/H² | v, then w |
| {v}, {u, w} | H·2β³/H³ | sum over u |
| {u, v}, {v, w} | H·4β³/H³ | sum over v |
| {u, v}, {w, z} | H²·4β⁴/H⁴ | sum over u and w |

All are at most 4β⁴/H² = 64B⁴/H², also if each contact length allows 2 values, as β ≥ 10. A piece has at most 3K₀ entries, so at most 9K₀² ordered pairs; times 2H pieces gives the first claim. One entry with its piece: at most 2β²/H for each of 3K₀ entries. Equal entries: for each of at most 9K₀²/2 pairs of entries add the bound over the at most H common values: 2H·(9K₀²/2)·4β⁴/H = 36K₀²β⁴ = 576K₀²B⁴. ∎

Later changes of the weights, such as leaving rows out or a factor below 1, only lower loads. The exception is covered by κ(λ) in [Lemma C](contacts_B.md#5-proof-of-lemma-c), which adds the two. So **κ ≥ 1152K₀²B⁴/H**, that is H large, is all that is needed here.

---

# Statement 3: a reading of Folz

This part is not a lemma. It says what his text gives and needs, as I read it.

## 7. L1 to L4, and every limit in his §§14 to 16

| | his place | why |
|---|---|---|
| L1 | §14.3, last paragraphs | R = ⌈ωH⌉. The exchange changes only the z, also in the version of [supplies](supplies_B.md) §3 |
| L2 | §14.2, first paragraph; §14.4 | one factor for a whole window, in [1/2, 3/2]. An open window has each anchor with chance ≤ ξ/(φ⌊τH⌋), φ > 1/3, so ≤ 6ξ/(τH) ≤ 1/(τH) |
| L3 | §14.5, first two paragraphs | the new number is uniform on the legal part of the middle third, which has at least H/5 places if δ is below an absolute constant and H ≥ 1/δ. A leaf restored with its parent has only a new number |
| L4 | §14.5, §15.2 | the outside neighbours of an open path window are different nodes, as T is a tree; a path window has no contact ([supplies](supplies_B.md), Lemma 1); each mobile node has at most one |

| his place | what he writes | what is needed | given by |
|---|---|---|---|
| 14.1 | fractions omitted, n/H−1, α₀, ω below δ | an order of constants | opening; ω fixed |
| 14.1 | later discards and selection errors cost less than ωH | 3K₀·eH ≤ ωH/10 | e ≤ ω/(30K₀) |
| 14.3 | O(1) for each interval, O(1/H) for each value | bounded | supplies, §5 row 14.3 |
| Claim 14.2 | O(ω+1/R) | 1/R ≤ ω: H ≥ ω⁻² | H large |
| **14.4** | at least R/4 shifts allow each number; φ > 1/3; ⌊τH⌋ windows; up to (M/H)^(k−1) | **rounding of R and of τH.** Each number has chance ≥ 1/(5H). The factor then differs from 1 by at most 3·5^k·γ/τ, which is at most 0.19 for γ = τ/10⁴ | H large |
| 14.5 | O(δH+1) used entries in the middle third | H ≥ 1/δ, δ below an absolute constant | H large; the order of constants |
| 15, 15.2 | rows with an entry twice cost O(1) | 576K₀²B⁴ ≤ eH | Lemma P |
| 15.1 | limits of the shares along a subsequence; largest share not listed is o(H) | share ≤ κ(λ) | the ladder, [contacts](contacts_B.md) §5.3 |
| 15.1 | blocks of large fixed width; at most νH lost | W ≥ 320Λ′/(λν) | contacts §5.1 |
| 15.2 | pair load o(1) | ≤ κ = cλ^(K+2)/b² | contacts §5.2 for the exception, Lemma P for the others |
| 15.2 | rows with a shared choice cost o(H) | ≤ 0.01eH | Lemma Q, §3.1 |
| 4.2(iii) | uncovered entries, o(M) | ≤ 7eH with e ≤ e₀ | **Lemma R** |
| 15.3, first list | Ω(Q) offers after an error o(H) | error ≤ half of p₁Q/2 | below |
| 15.3, second lists | Ω(j) pairs, r\* ≤ j, r\* = ⌊Q/100⌋ | error ≤ half of p₁⁴·0.1j; smallest at j = Q/100 | below |
| 15.3, third lists | Ω(H) for up to k neighbours | error ≤ half of p₁^(k+1)·H/20 | below |
| 15.3 | sizes of A, P, D differ from their means by o(H) | with the O(δH) of §16 at most ρM | e, δ small against ρ |
| 15.3, prefixes | gaps at most O(δr+ωH) for every r | score error ≤ ωH/10 | e ≤ ω/(30K₀); polynomially many scores |
| 16, long edges | δ and ωH small against δr\* | ω ≤ c₀δ²qα and c₀ small (q of the opening) | ω fixed |
| 16, middle numbers | O(δH), O(α₀n) used against Ω(H) | δ small against c(3), c(d); α after c(g) | the order of constants |
| 16, last count | each symmetric difference O(δH) below ρM | 2500δH ≤ ρM | δ ≤ ρ/10⁶ |
| 16, end | contradiction to a sequence of trees | an explicit "n large" | all of the above |

**The lists** are further counts, not scores. Use the error H^(q−1/3) quoted in §4; it tends to 0 against everything. With the error eH^q one must also ask c₀δ² ≤ p₁⁴/100, which can be had, as c₀ and δ come after p₁.

So three things replace his o(H): a score error e; further counts with error H^(q−1/3); κ for pair loads. I read his §§14 to 16 once more for this and found no other limit.

## 8. What each constant costs

| constant | value | depends on | exponentials |
|---|---|---|---|
| γ | τ/10⁴ | τ | none |
| ξ | η/100 ([contacts](contacts_B.md), §5.1) | η | none |
| θ | min(ξ/2, 10⁻²⁵γ) | γ, ξ | none: linear |
| p₁ | 10⁻¹⁹θ | θ | none |
| **ρ, e₀** | 10⁻¹⁵⁰θ²⁴ | θ | none: a fixed power |
| **b₀** | 600 | nothing | none |
| C₀ | 12 from the reserve, plus at most 7 from the tree | nothing | none |
| **c(k)** | p₁^(k+1)/40: numbers of one parity in the middle fifth, marked, with k marked different lengths to given numbers | θ, k | **one, in k** |

*Why c(k) has this size.* In the middle fifth there are H/10−O(1) numbers x of one parity. At most k give a length 0, and two lengths agree only at a midpoint, at most k(k−1)/2 values. So at least H/10−O(k²) numbers x have k different distances to the given numbers, all in J (the given numbers are in 0..M, or outside by less than 0.1H). Each is good with chance at least p₁^(k+1), by item 2. *If one of the given numbers is 0, its length equals x for every x. For leaves x must then be marked as a number and as a length; item 2 allows this, so nothing is refused.* H large halves the count once: at least p₁^(k+1)H/20 − O(k²) ≥ c(k)H.

## 9. My check

**Verdicts.** *Lemma R* **holds**, *Lemma P* **holds**, I found no gap in either. *The reading* (§7): no gap found; it is as good as my understanding of his text. A limit of this check: it does not cover the order of the finish in his §16, nor his §14 beyond L1 to L4.

**What I attacked hardest.** (1) *Exactness:* whether any of "chance = load", "each row has one designated use" or "each packet has one port" fails for an integer with several roles. No. (2) *Coincidences:* the list of forms that do not vary in (R3), by elimination and by machine; they are the ones in R1 and no others. (3) *The rotation:* whether an entry can be counted in no step. The total h²s and the number of entries per coordinate agree with the run below. (4) *Number 0:* what the repair and item 2 do when number and length are one integer.

**Programs** ([folder](../../tools/meet/referee/check_reserve_B/), `run.sh`, about a minute), written from the text. What they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `exact.py` | (V1), (V2); 60 sets of real packets for each kind at M = 3·10¹⁰; (R3) by elimination; the rule at the ends of its ranges; number and length at one integer, also with a neighbour on 0; the constants in fractions, for nine values of θ; the table of Lemma P on 60 random laws | all hold. 34 million completions, at most 3.0q refused where 14q are allowed; the pair loads reach at most 0.012 of the bound |
| `whole_leaf.py` | **leaf windows, steps 1 to 5 in one run**, from one changed parent, one number and one length (drawn at random, the ends of the ranges favoured) to the end. Not done before | 4 runs (`run.sh` does two): 43367 to 98753 basic steps, rotations with s up to 197562, up to 14.4 million final rows, all valid; what they cover is exactly what was to be covered |

In `whole_leaf.py` the layout is a test layout (centres 0.40M, 0.65M, K = M/12000, chances 0.6 and 0.9, larger sign pieces), entries are compared through sums of two independent 64-bit codes, and 49 of 50 packet regroupings enter by their net effect, which `exact.py` checks. For paths such a run is out of reach (25²⁷); the [first version's program](../../tools/meet/referee/check_reserve/) runs steps 1, 2 and steps 3 to 5 apart.

*Not tested:* the true chances θ and p₁, Lemma Q together with the reserve.

## 10. What differs from the first version

**Arguments changed: none. Constants changed: none.** Repairs of wording:

| | where | now |
|---|---|---|
| R1 | (R3) | the forms that do not vary with a given length are listed and shown non-zero |
| R2 | §5, step 1 | new pairs with gap g and 0.04M < \|Z\| ≤ 0.05M: the rule is used, though they are no prescription |
| R3 | Lemma R, items 1, 4 | numbers 1..M for leaves, 0..M for paths |
| R4 | §3.2, Loads | 20q² for 16q² |
| P1 | §6 | first, open and new chances are added, at most 7.5/(ωτH); no "2^s cases" |
| P2 | §8, c(k) | O(k²) for O(k) |
| S1 | §7 | row for his §14.4 |
| helm | §8, c(k) | "for leaves, not equal to x" is gone; item 2 now says that one integer may be in P and in D |
| B1 | Lemma 3 | h²s further ports; h(h+1)s had counted the requests too |
| B2 | §5, step 2 | the row for two odd columns has 0.005M choices (one parity), not 0.009M; it needs one mark only, so there is ample room |
| B3 | Lemma P | the exception is about two *entries of one node*, not about two objects: the same number and length may also meet in other rows |
| B4 | Lemma P, equal entries | the sum over the common value is written out; same constant |
| B5 | §6, L4 | "each node of reference has at most one contact" is stated; with two contacts at the two ends of an open window N₁ ≠ N₂ could fail |
| B6 | §5, sizes | one count for all bad uses and ports, 2·10⁴⁵m |
