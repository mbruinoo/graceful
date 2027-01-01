# The reserve, with errors that do not shrink (1 Jan 2027 UTC)

*Replaced by [reader B's version](reserve_B.md) (Lemmas R and P Proved, 1 Jan 2027). In §7 below the words "for leaves, not equal to x" are wrong and are gone there.*

**The reserve works with errors eH for a fixed small e: no step of it needs an error that shrinks with H, and no second selection round is needed (Lemma R). All its constants are powers of the constants before it, so it costs no exponential; only a list for k neighbours costs one, in k.** The second sentence the proof leaned on also holds: every other pair of entries of one piece has load at most 1152K₀²(5/(ωτ))⁴/H (Lemma P).

Why it matters: [the contacts](contacts_B.md) and the page that joins the four pieces used both as readings of Folz's text. Here they are statements with proofs and numbers.

| | says | my verdict |
|---|---|---|
| **Lemma R** (§§2 to 4) | a set of window parents, numbers and lengths, marked at random, can be completed *exactly* after any change of up to ρM entries in each kind, given a selection with error e. Here ρ = e = 10⁻¹⁵⁰θ²⁴ | **holds**; written argument, by hand |
| **Lemma P** (§5) | pair loads inside a piece are at most C₃/H, C₃ from K₀, ω, τ only | **holds**, for laws with the properties L1 to L4 of §5, which Folz's §14 provides |
| **the list** (§6) | every "o(H)", "o(1)", "limit" of Folz's §§14 to 16, with what each needs | none needs a shrinking error |

**Status:** a written argument by one AI, unrefereed. No step is machine-only; the [programs](../../tools/meet/referee/check_reserve/) only test, and one carries the whole repair out.

**Method and credit.** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§3, 4, 15.2 (read only, nothing run or copied), who builds on Montgomery, Dumas and Younso: designated entries, packets that give up one entry, the way to the centres, the signs, the rotation, the spread weights. Ours: every constant; one coin for a packet instead of one for each of its entries; halving steps near the centres; the bound that allows a fixed e. [Lemma Q](contacts_B.md#2-lemma-q) is used as stated.

*A small example* (leaf windows). Parents 50, 60, numbers 53, 64, lengths 3, 4: completed by 50–53 and 60–64. Now replace the length 4 by 6. The counts and the parity are right, but 50, 60, 53, 64 have no completion with lengths 3, 6. Open a third row, 58–59 with length 1. Then 50–53 (3), 58–64 (6), 60–59 (1) uses everything. The lemma says that with many spare rows this always succeeds, if counts and parity are right.

## 1. Words

| word | plain meaning |
|---|---|
| M, H | the free numbers are 0, …, M; H = M+1. J = {1, …, ⌊0.8M⌋} are the lengths of the reserve |
| window row, leaf | (a, x), a the number of the parent, x of the leaf; length \|x−a\|. All ≥ 1 |
| window row, path | (a, x, y, b); lengths \|x−a\|, \|y−x\|, \|b−y\|. The ends a, b lie in [0.45M, 0.55M] |
| k, h | numbers in a row: 2 or 4; entries in a row: 3 (a, x, length) or 6 (the pair (a, b), x, y, three lengths) |
| A, P, D | the marked parents (or pairs of ends), numbers x and y, lengths |
| displacement | how far an entry is from a fixed centre of its column |
| designated | each ordinary row has one entry by which it may be *opened*: that entry is taken out and the others are to be covered anew |
| packet, port | a block of 6 or 12 rows that can be regrouped so that exactly one chosen entry, the port, comes free |
| idle, active | a packet not used, or used, by its coin |

**Centres.** Leaf: a at 0.500M, x at 0.501M. Path: a, x, y, b at 0.500M, 0.501M, 0.503M, 0.499M. All rounded down. The fixed difference b−a of the path centres is g < 0, about −0.001M. Lengths are taken with sign: x−a, y−x, b−y; their centres are the differences.

**Potentials.** Let a row have displacements Z (of a, and of b), X, Y. Put potentials 0, Z, X, Y on four points (0, Z, X on three, for leaves). The displacements of the h entries are then the differences of potentials over all pairs of points: Z, X, Y, X−Z, Y−X, Z−Y. A list of h numbers is *a row* if it comes from potentials.

K = ⌊M/(3·10⁷)⌋.

## 2. Lemma R

> **Lemma R.** *Let 0 < γ ≤ 1, 0 < ξ ≤ 1/6, and fix the kind of window. Put*
>
> *θ = min(ξ/2, 10⁻²⁵γ), p₁ = 10⁻¹⁹θ, ρ = e₀ = 10⁻¹⁵⁰θ²⁴.*
>
> *For M large there are at most 20H independent choices and random marks A, P, D such that each mark looks at ≤ b₀ = 600 choices, each choice is looked at by ≤ b₀ marks, and:*
> 1. *all numbers in A (both ends of pairs) and P are different. For leaves A∩D = ∅. For paths every pair has b−a = g; at least 0.07M pairs are on offer. Each offered pair, each leaf parent in 1..M, each number that can be supplied and each length in J is marked with chance at least p₁ and at most ξ (also all uses of one number as an end together);*
> 2. *any k compatible marks hold together with chance at least p₁^k. (Compatible: different numbers; for leaves, no number that is asked to be in A and also in P or D.)*
> 3. *there is a signed weight w on {0..M}^k with |w| ≤ γ/M^(k−1), whose sums over each single number and each single signed difference are those of a weighting of window rows that gives each anchor, number and length exactly the chance of its mark;*
> 4. *there are rows (at most 6 objects each, at most 12H objects, pair load at most 500/M) and further counts as in Lemma Q, such that the following holds for each selection with error e ≤ e₀. Change each of A, P, D in at most ρM entries; numbers stay different and in range; new pairs (a, b) may have any different ends in [0.45M, 0.55M]. If then |P| = (k/2)|A|, |D| = (k−1)|A|, and the sum of D has the parity of the sum of all ends (for leaves: of all numbers in A and P), then the changed sets are exactly the entries of disjoint window rows.*

*Why it is enough that e is fixed.* An error eH leaves at most 7eH marked entries uncovered. Each is repaired by opening a bounded number of rows. So the repair uses up at most a fixed multiple of eH entries, and it always has a fixed share of H to choose from. Errors of this kind add; they are never compared with something smaller than a share of H.

### 2.1 Packets

Leaf: V = (0, 1, 3), S = {1, 2, 3}, W = (0, 1, 5), all 6 permutations. Path: V = (0, 1, 3, 7), S = {1, 2, 3, 4, 6, 7}, W = (0, 2, 13, 18), the 12 even permutations.

(V1) *For each column, the differences of πV, over the permutations π, are the numbers ±s, s ∈ S, each once.* An ordered pair of points is sent to each ordered pair by exactly one π (on four points one of the two completions is even), and the differences of V are the different numbers in S.

(V2) *The products r·Wᵢ, r ∈ ±S, Wᵢ the difference of W in column i, are all different.* By the lists: differences 1, 4, 5 of W for leaves, 2, 5, 11, 13, 16, 18 for paths.

For a column i and |t| ≤ 6K the **packet** (i, t) has the rows d·πV−100K·W, d = 100K·Wᵢ+t. Its entries in column j are r(100KWᵢ+t)−100KWⱼ. By (V1) each r ∈ ±S occurs once. For j = i, r = 1 this is t: the **port**.

* *All entries of all packets are different.* In one column the ranges for different (r, i) are at distance at least 100K, and each is at most 42K wide to either side; in one range the value determines t. All displacements are at most 14442K < 0.0005M, so entries of different columns differ too, and lengths are not 0.
* *One port from each column.* Let U = (t₁, …, t_h) be a row, and take the h packets (i, tᵢ). Then U+100KW is also a row; call it U′, with entries dᵢ. Together the packets have in each column the entries s·dᵢ, s ∈ ±S, minus the constant. The rows s·πU′, s ∈ S, have by (V1) the same entries. So the packets can be regrouped into the rows s·πU′−100KW. One of these, s = 1 and π the identity, is U itself. **Leaving it out frees exactly the h ports.**

### 2.2 The marks

*Packets.* Each packet has a coin and is active with chance θ. Then each integer used by it has that use only. (An integer meets at most one packet in the same role; for leaves, in any role.)

*Ordinary rows.* For each **prescription** (i, t) of §2.3 take every admissible completion with weight θ/M^j, where j = 1 for leaves and 2 for paths is the count of free numbers; its designated entry is (i, t), sign included.

* *Loads.* Let q = 2⌊K/100⌋+1 be the count of values of each free number, M/(1.8·10⁹) ≤ q ≤ M/(1.4·10⁹). An entry's displacement moves with t at a rate of at least 1/15, or does not depend on t but on a free number. So for one prescribed column a given entry lies in at most max(16q², 1.7Mq) ordinary rows (leaf: 16q). Over all columns, signs and roles its load is below 10⁻⁶θ.
* *Designated entries.* At least half of the q^j completions are admissible (§2.3). So each prescribed entry has designated load at least θq^j/(2M^j) ≥ **p₁**.
* *Pair loads.* Two entries of a row are two independent conditions on its potentials. So at most 6·2M·6² rows with weight θ/M² contain both (paths; for leaves a bounded number with weight θ/M): at most 500θ/M.

*The offer.* Let p be the load of an entry from ordinary rows.

* *Path.* Each integer makes one choice as a number, and one as a length. If its packet is idle, it offers itself as a supplied number with chance p/(chance of idle). For a pair (a, a+g) of load p both ends must offer; each does with chance (p/p₀)^(1/2), p₀ the chance that the packets at both ends are idle. So the pair is marked with chance exactly p from ordinary rows. All offers of one integer exclude each other; they add up to less than 1.
* *Leaf.* If the packet is idle, a fair coin decides whether the integer may be a parent; if not, it may be a number and, independently, a length. The chances are doubled accordingly.
* *Uses.* One more choice splits an offered entry among its designated uses (one for each column and sign) and "the rest", in proportion to the loads. Each use is its own object. There are at most 3+2+7 for an integer.

So the chance of each object is *equal* to its load, and a mark has chance (load from active packets)+(ordinary load) ≤ 2θ ≤ ξ. A mark looks at two packets, two offers and one split at most. A packet has at most 84 integers with at most 7 uses each: below 600.

*Item 2.* Every allowed entry is prescribed. Given that all packets concerned are idle, offers at different integers are independent (for leaves, number and length at one integer have a better joint chance than the product). Being idle helps every other idleness. So the joint chance is at least the product. Item 1 follows, with pairs offered for |Z| ≤ 0.04M. ∎

### 2.3 The rule for completing a row

Given an entry (i, t), t the difference of potentials between two points; call them the tail u (potential 0 for the moment) and the head v (potential t). Put the other potentials, each independently, at most ⌊K/100⌋ away from

* **the middle** ⌊t/2⌋, if the window is a leaf, or |t| ≤ 0.07M, or the column is the middle length Y−X;
* otherwise **one fifteenth** of the way from e to the other end, where e is the one of u, v that is the point 0 or the point Z (the point 0 if both are; that does not occur, as |Z| ≤ 0.04M).

*Prescriptions:* all |t| ≤ 0.49M (for pairs |t| ≤ 0.04M); also all of the range for a number in column X, a leaf parent, and a positive length in the sole or middle column. Not the length 0, nor the signed length g for paths.

(R1) *Every other displacement is at most max(K, 0.53|t|) in the first case, at most 0.934|t| in the second*, for K ≥ 1000. Halves: |t|/2+K/50+2. Fifteenths: 14|t|/15+K/50+2.

(R2) *Ranges.* The point Z moves by at most 0.0334M+K/50 or 0.035M+K/50, so both ends stay within [0.46M, 0.54M]. Other displacements are at most 0.468M. For leaves both numbers stay within [0.09M, 0.91M], apart from a given one. So numbers lie in [0, M] and lengths in J, and every new displacement is itself prescribed.

(R3) *Admissible:* numbers different, lengths different in size and not 0, no signed length g, and for leaves no number equal to a length. This refuses at most 15q of the q² completions (at most 6 of q for leaves). Each coincidence is one linear equation in the free numbers, never an identity: every other entry varies with them; y−x ≠ 0 separates x, y; the three signed lengths add up to g, so if one of them is ℓ ≠ g, the other two are not opposite; and if none is fixed, they vary independently in pairs.

### 2.4 The weight w (item 3)

Let ν give each packet row weight θ, each ordinary row its weight. By §2.2 its loads are the chances of the marks; each is at most 2θ. There are 2k−1 forms f: k numbers and k−1 differences. At most one number of a row is within 0.005M of an end of {0..M} (the others have displacement ≤ 0.475M). Split ν by which number that is, and by the end.

For a group and a form f let U_f be the average over shifts that leave f unchanged: the numbers not in f move independently by −K..K, the two of a difference move together, and a number near an end moves inward only, by 0..2K. These averages commute, keep the sums over f, and use at least (K+1)^(k−1) shifts. Put

> w = ν−Π_f(1−U_f)ν.

*Sums.* The factor 1−U_f, put last, makes all sums over f zero. So w has the sums of ν. *Size.* ν itself cancels. Every other term begins with some U_f; its value at a point is an average over different rows with the same f, so at most 2θ/(K+1)^(k−1). There are at most 2^(2k−1) ≤ 128 terms. So |w| ≤ 256θ·(3·10⁷/M)^(k−1) ≤ 10²⁵θ/M^(k−1) ≤ γ/M^(k−1). *Range.* At most 7 shifts of at most 2K do not leave {0..M}. ∎

## 3. Rows, counts, and what a selection gives

*Rows for Lemma Q:* the ordinary rows with their objects (one designated use, the others "the rest"). *Scores:* 1 for each row. *Further counts:* the number of available objects; and for each situation of §4 in which a free number, or two, must be chosen, the number of choices for which all the marks asked for hold. A situation is given by a bounded number of integers of size O(M), so the counts are polynomially many. Each asked-for entry changes with the free numbers, so one choice of the reserve enters at most O(M^(j−1)) terms.

Let the selection have error e, and let W be the total weight.

* *Uncovered entries.* At least W−eH rows are selected, and at most hW+eH objects are available. So at most (h+1)eH ≤ **7eH** available objects are in no selected row. All entries of active packets are covered.
* *Counts.* Lemma Q's proof gives each further count within a share H^(−1/3) of its range. We use only that it is at least half its mean. (This needs e below half the smallest mean, which e₀ is, or H large.)

*Blocking.* Call an entry **bad** if its object is uncovered, or its row has been opened or destroyed, or its packet has been used or destroyed. A bad entry in a given column spoils at most q^(j−1) choices, as the entry is a non-constant form in the free numbers.

## 4. The repair

Let m = ρM+eH. Destroy every selected row or active packet that holds an entry to be taken out. The **terminals** are all entries that must be covered and are not. Each change gives at most 72 of them, so

> T₀ ≤ 3ρM·72+7eH ≤ 216m.

At every moment: *what must be covered = final rows made so far + terminals + intact rows + intact packets.* All steps keep this. They also keep |P| = (k/2)|A|, |D| = (k−1)|A| and the parity for the terminals, since whole rows are added or removed.

**Basic step at a terminal (i, t).** Choose a completion by the rule such that each other entry u is designated, in its column and with its sign, on an intact selected row R_u. Make this row final. Open the R_u: their other entries become terminals. The R_u are different, since each row has one designated entry. A terminal is replaced by at most (h−1)² ≤ 25 new ones, all within max(K, f(f(|t|))), with f as in (R1), because R_u was itself made by the rule.

*There is a choice* as long as the number of bad entries is at most qp₁⁵/8: the count is at least ½·(q²/2)·p₁⁵ and each bad entry spoils at most q (for leaves: q^0, and p₁²).

**Step 1: one basic step for every terminal** (numbers in column X, lengths positive in the sole or middle column, leaf parents as they are, pairs with gap g as they are). A pair (a, b) with another gap is completed directly: x within 0.01M of 0.40M, y within 0.01M of 0.60M, and the five entries x, y, x−a, y−x, b−y designated on intact rows. Afterwards every pair has gap g. T₁ ≤ 25T₀.

**Step 2: columns and signs.** Give the numbers and lengths anew to their columns in equal counts n = T₁/h, all lengths positive. Displacements stay below 0.49M. For a length column let E be (the sum of its signed lengths)−(what the numbers demand: heads minus tails). The sum of all E is even, by the parity condition (numbers inside a path count twice).

* *Two odd ones* (paths only). Open a row whose length in the third column is designated, lies in [0.02M, 0.03M], and has the parity opposite to g. Its other two lengths have different parities; put each into the other's column. Both E change by an odd number.
* *All even.* To remove E = 2w ≠ 0 cut w into at most 1+100|w|/M whole numbers v ≠ 0 of size at most 0.01M (up to rounding). For each open two rows with designated signed lengths r and v−r in this column, r ∈ [0.02M, 0.03M], and put these two lengths back with the opposite sign. E falls by 2v. As v ≠ 0, the two lengths differ in size.

|E| ≤ 1.5Mn, so at most 75n+2 pieces per column: T₂ ≤ 480·T₁. Now **all columns have the same count, and the sums of the displacements form a row.** Both facts survive all later steps.

*Choices:* at least 0.009M values r, each good with chance ≥ p₁²; a bad entry spoils 2.

**Step 3: to the centres.** Basic steps in the assigned columns as long as |t| > K. By (R1) fifteen rounds lead from 0.49M to 0.07M (0.934³⁰ < 1/7) and twelve more to K (0.53²⁴ < 1/(2.1·10⁶)). For leaves 14 rounds suffice. So at most

> T₃ ≤ 25²⁷·480·25·216·m ≤ 10⁴⁵·m

terminals appear in all, all small in the end, and at most 2T₃ rows are opened.

**Step 4: borrowing ports.** For each small terminal take a completion by the rule whose other entries are ports of different intact active packets; by (R1) they are at most K. This row is final. The borrowed ports: s in each column, s ≤ T₃, sums forming a row. If s < 3, add three rows of ports with potentials at most K/3, to be put back at the end.

**Step 5: the rotation.** It remains to free exactly the borrowed ports.

> **Lemma 3 (rotation).** *Let each of the h columns ask for s ≥ 3 different ports x₀, …, x_{s−1} of size at most K, the sums forming a row. Then the requests, and only they, can be freed with the help of h(h+1)s further entries of size at most 6K, all different, such that each free whole number chosen decides at most 24 of them (8 for leaves), each of the form ±u+const in this number u.*

*Proof.* Let S be the potentials of the sums; for a column L = p−q write L(S) for its difference. Order the requests of each column so that x₀+…+x_{i−1} stays within 2K of i·L(S)/s: the deviations x−L(S)/s are at most 2K and add up to 0, so always take one of sign opposite to the present error. Let Z₀, …, Z_{s−1} be free vectors of potentials, 0 at the point 0, otherwise whole numbers in [−K/10, K/10], and Z_s = Z₀. Put

Fᵢ = ⌊iS/s⌋+Zᵢ, Tᵢ = L(Fᵢ)−(x₀+…+x_{i−1}), yᵢ = L(F_{i+1}−Fᵢ).

Then T_s = T₀ and T_{i+1}−Tᵢ = yᵢ−xᵢ.

1. Free the s rows of ports F_{i+1}−Fᵢ. In each column this frees y₀, …, y_{s−1}.
2. For each column L = p−q, with r, t the other points (no t for leaves), and each i, free the row with p−q = xᵢ, p−r = Tᵢ, p−t = −T_{i+1}. Then raise p by yᵢ−xᵢ and make that row final. It has p−q = yᵢ, p−r = T_{i+1}, p−t = −Tᵢ, and the other differences as before. Over all i this uses y₀, …, y_{s−1}; the T's and −T's used are the freed ones in another order, since T_s = T₀. So the net gain is x₀, …, x_{s−1}.

*Sizes.* |Tᵢ| ≤ 2K+0.2K+2, |yᵢ| ≤ 1.4K+2, the other differences at most |Tᵢ|+|T_{i+1}| or |T|+|x|: below 6K.

*Different.* In one column C the entries have the non-zero forms C(Z_{i+1})−C(Zᵢ) for its own yᵢ; and, for each other column L, either ±L(Zᵢ), or ±L(Z_{i+1}), or −L(Zᵢ)−L(Z_{i+1}), always of the same kind for the pair (L, C). For s ≥ 3 these forms are different from each other and from 0. So each coincidence, also with a request or with a port used before, is one equation; it excludes at most one value of the last number in it. *Count:* a coordinate of Zᵢ enters 3 columns L (2 for leaves), in each 2 of the y and at most 6 (2) entries of step 2. ∎

Apply it with intact active packets for all further entries; each row of ports is freed as in §2.1. Choose the coordinates one after another. At least half of θ²⁴·K/6 values have all their ports active. Spoiled are at most 24 values for each bad or already used port and for each request (fewer than 50(s+3)+T₀ in all), and at most 24² for coincidences among the entries still to come. So s ≤ T₃ with 1300(T₃+3) ≤ θ²⁴K/12 is enough. Then put the padding rows back. Everything is covered exactly. ∎

**The size of ρ and e₀.** With T₃ ≤ 10⁴⁵m, K = M/(3·10⁷), q ≥ M/(1.8·10⁹) and p₁ ≥ 10⁻¹⁹θ (the exact value is above 1.5·10⁻¹⁹θ):

| where | room | 
|---|---|
| basic steps | qp₁⁵/8 ≥ 10⁻¹⁰⁵θ⁵M |
| signs | 10⁻⁴²θ²M |
| rotation | 10⁻¹²θ²⁴M |

All exceed 2·10⁴⁵·(ρM+e₀H) for ρ = e₀ = 10⁻¹⁵⁰θ²⁴. **This proves Lemma R.** ∎

**Does any step need an error that shrinks with H? No.** I looked for one in four places: uncovered entries after the selection (they only enter T₀); the counts of choices (half the mean is enough); the sums in step 2 (an error of size M·n costs O(n) rows, not more); the rotation (s may be a fixed share of K). Exactness comes from the regrouping, not from small errors. Only "M large" remains, for rounding and for the deviations in Lemma Q.

## 5. Lemma P: the other pair loads

*Setting.* A piece has at most K₀ nodes; there are at most 2H pieces. Its *nodes of reference* are its placed nodes, with the two ends of an open path window counted as one. The laws have these properties (Folz §14; for the exchange, [supplies](supplies_B.md) §3):

* **L1.** Before changes, and given one common shift e₀, each node has the number z+(own shift)−e₀. The own shifts are uniform on 0..R with R ≥ ωH, independent of each other and of all z.
* **L2.** Given e₀, windows are independent of the rest. A complete window has at most 3/2 times its former weight at each value; an open one has each anchor with chance at most 6ξ/(τH) ≤ 1/(τH).
* **L3.** A node may be given a *new* number: given all numbers before changes and all earlier new ones, each value has chance at most 5/H.
* **L4.** Each entry is one of: the number of a node of reference; the length of an edge between two of them; the length v−c of a contact. No two edges join the same two nodes of reference.

> **Lemma P.** *Put B = 5/(ωτ). Let x ≠ y be two objects other than (the number of a node, the length of the same node's contact). Their pair load is at most **1152K₀²B⁴/H**. The pair load of a piece with an entry is at most 24K₀B²/H. The rows that use one number twice, or one length twice, weigh together at most 576K₀²B⁴.*

*Proof.* *s given nodes of reference have given numbers with chance at most (2B/H)^s.* Each of them has its first number or a new one: 2^s cases. Reveal first numbers, then new ones. Each is hit with chance at most max(3/(2ωH), 1/(τH), 5/H) ≤ B/H given the others: for first numbers because own shifts are independent, with the factor 3/2 of L2; windows not asked about have total weight 1 given e₀.

A number or a contact length fixes one node. An edge length fixes one end when the other is given, up to 2 values. For two different entries of one piece let N₁, N₂ be their sets of nodes. By L4 and the exception, N₁ ≠ N₂. Put β = 2B ≥ 1.

| N₁, N₂ | chance at most |
|---|---|
| two nodes | β²/H² |
| {v}, {v, w} | 2β²/H² |
| {v}, {u, w} | H·2β³/H³ |
| {u, v}, {v, w} | H·4β³/H³ |
| {u, v}, {w, z} | H²·4β⁴/H⁴ |

All are at most 4β⁴/H² = 64B⁴/H². A piece has at most 3K₀ entries, so at most 9K₀² ordered pairs; times 2H pieces: the first claim. For one entry with its piece: at most 2β²/H for each of 3K₀ entries. For equal entries use one condition less: at most 2β⁴/H for each pair, by the same table; times 9K₀²·2H. ∎

A pair object (site, number) fixes one node, like a number, so it is included. Later changes of the weights, such as leaving rows out or the factor 1−C₀δ, only lower loads. The exception is what κ(λ) in Lemma C is for. So **κ ≥ 1152K₀²B⁴/H**, that is H large, is all that is needed.

## 6. Every limit in Folz's §§14 to 16

| his place | what he writes | what is needed | given by |
|---|---|---|---|
| 14.1 | fractions omitted, n/H−1, α₀, ω below δ | an order of constants | opening; ω fixed |
| 14.1 | later discards and selection errors cost less than ωH | eH·3K₀ ≤ ωH/10 | e ≤ ω/(30K₀) |
| 14.3 | O(1) for each interval, O(1/H) for each value | bounded | supplies, §5 row 14.3 |
| Claim 14.2 | O(ω+1/R) | 1/R ≤ ω: H ≥ ω⁻² | H large |
| 14.5 | O(δH+1) used entries in the middle third | H ≥ 1/δ | H large |
| 15, 15.2 | rows with an entry twice cost O(1) | 576K₀²B⁴ ≤ eH | Lemma P |
| 15.1 | limits of the shares along a subsequence; largest share not listed is o(H) | share ≤ κ(λ) | the ladder, [contacts](contacts_B.md) §5.3 |
| 15.1 | blocks of large fixed width; at most νH lost | W ≥ 320Λ′/(λν) | contacts §5.1 |
| 15.2 | pair load o(1) | ≤ κ = cλ^(K+2)/b² | contacts §5.2 for the exception, Lemma P for the others |
| 15.2 | rows with a shared choice cost o(H) | ≤ 0.01eH | Lemma Q, §3.1 |
| 4.2(iii) | uncovered entries, o(M) | ≤ 7eH with e ≤ e₀ | **Lemma R** |
| 15.3, first list | Ω(Q) offers after an error o(H) | error ≤ half of p₁Q/2 | next paragraph |
| 15.3, second lists | Ω(j) pairs, r\* ≤ j, r\* = ⌊Q/100⌋ | error ≤ half of p₁⁴·0.1j; smallest at j = Q/100 | next paragraph |
| 15.3, third lists | Ω(H) for up to k neighbours | error ≤ half of p₁^(k+1)·H/20 | next paragraph |
| 15.3 | sizes of A, P, D differ from their means by o(H) | with the O(δH) of §16 at most ρM | e, δ small against ρ |
| 15.3, prefixes | gaps at most O(δr+ωH) for every r | score error ≤ ωH/10 | e ≤ ω/(30K₀); the scores are polynomially many |
| 16, long edges | δ and ωH small against δr\* | ω ≤ c₀δ²qα and c₀ small | ω fixed |
| 16, middle numbers | O(δH), O(α₀n) used against Ω(H) | δ small against c(3), c(d); α after c(g) | the order of constants |
| 16, last count | each symmetric difference O(δH) below ρM | δ small against ρ | the order of constants |
| 16, end | contradiction to a sequence of trees | an explicit "n large" | all of the above |

**The lists.** They are *further counts* of Lemma Q, and not scores. Its statement gives them an error e·H^q; its proof (§3.4 there) gives H^(q−1/3), which tends to 0 against everything. *The joined page should use the second form.* If it uses the first, it must also ask c₀δ² ≤ p₁⁴/100, since e·H ≤ ωH/(30K₀) ≤ c₀δ²Q/(30K₀) has to be below p₁⁴Q/4000. That can be had, as c₀ and δ come after p₁. The first list alone would need less.

So three things replace o(H): a score error e, used for the reserve and all gaps; further counts with error H^(q−1/3); and κ for pair loads. I found no other limit in §§14 to 16.

## 7. What each constant costs

| constant | value | depends on | exponentials |
|---|---|---|---|
| γ | τ/10⁴: then the changed window weights in §14.4 stay within a factor 1/2 to 3/2 (it needs γ·(6/τ)·5^k ≤ 1/2, up to M/H) | τ | none: linear |
| ξ | η/100 (contacts, §5.1) | η | none |
| θ | min(ξ/2, 10⁻²⁵γ) | γ, ξ | none: linear |
| p₁ | 10⁻¹⁹θ | θ | none |
| **ρ, e₀** | 10⁻¹⁵⁰θ²⁴ | θ | none: a fixed power |
| **b₀** | 600 | nothing | none |
| C₀ | 12 from the reserve, plus at most 7 from the tree | nothing | none |
| **c(k)** | p₁^(k+1)/40: numbers of one parity in the middle fifth, marked, with k marked different lengths to given numbers | θ, k | **one, in k** |

With τ a power of η, all but c(k) are powers of η. c(3) is one too. c(d) and c(g) are of the form exp(−O(d·log(1/η))) and exp(−O(g·log(1/η))). The large factors 10⁻¹⁵⁰, 25²⁷ come from my choice of centres and packets; I made no effort to lower them.

*Why c(k) has this size:* at least H/10−O(k) numbers x of one parity are in the middle fifth with different distances to the k given numbers, all in J and, for leaves, not equal to x; each is good with chance at least p₁^(k+1); H large halves it once.

## 8. Changes for the other pages (not made)

* [contacts](contacts_B.md) §4, row "Folz §4": can now cite Lemma R; e is the smaller of ω/(30K₀) and e₀. Row "§15.2": Lemma P, constant 1152K₀²(5/(ωτ))⁴.
* One line of constants: "γ, ξ → θ → p₁, ρ, e₀", b₀ = 600, C₀ ≤ 19, c(k) as above. No order changes.
* *Still taken from Folz:* §14 (the laws, L1 to L4) and the order of the finish in §16.

## 9. Checks

[Folder](../../tools/meet/referee/check_reserve/), `run.sh`, about 15 seconds. What they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `check.py` | packets (V1), (V2), ranges; the rule at 96024 extreme choices of path rows; refused completions, also at values made to collide; the spread in fractions; the constants; pair loads exactly on a path of 4 nodes | all hold. At most 3 lines refused where 15 are allowed; pair loads at most 0.011 of the bound |
| `repair.py` | **carries out the repair**, marks drawn only when asked for, so that M can be 3·10¹⁷ with the true centres. Steps 1, 2 from arbitrary new anchors, numbers and lengths; steps 3 to 5 from lists near the centres (paths up to 3K; leaves up to 2500K, in a layout with other centres) | 12 runs, up to 327038 final rows: every row valid, no entry twice, and the entries of the rows are exactly those to be covered |

*Not tested:* steps 1 to 5 in one run from 0.5M (25²⁷ is out of reach; for leaves it took too much memory), the true chances (the runs use 0.5 and 0.93 for p₁ and θ), Lemma Q together with the reserve.

**Where a referee should press:** the offer for pairs in §2.2 (chance exactly equal to load); (R3), that no coincidence is an identity; the count of spoiled values in step 5; in §5, L2 and L3 as a reading of Folz's §§14.4, 14.5; whether the table of §6 is complete.
