# Large trees with few leaves

31 Dec 2026 · [brief](../../notes/briefs/2026-12-31_few_leaves.md) · programs [`holes.cpp`](holes.cpp) ([output](holes.out)), picture and check [`pathlike.py`](../figs/pathlike.py) · one writer, **unrefereed**

## 0. What was found

* **Trees with at most L leaves and all stretches at least αn long are graceful for large n (Theorem 7, unrefereed): see [`WEAVE.md`](WEAVE.md).** By hand, in rows; it needs the fan (§4.1) and nothing else of this page.
* **One rule decides nearly every small case.** Let a path fill a block of numbers and lengths that has a few holes. List the edges by low + high, smallest first. The sum of the first k can never be less than the k cheapest edge ends on each side. The difference is the **slack**. If the slack is negative somewhere, no path exists (Lemma 1). If it is never negative, a path was found in 769 of 853 cases, with up to 28 numbers and 1 to 7 holes (**Observation**, random samples).
* **The leaf share may tend to 0 (Theorem 4, unrefereed):** every large tree with degrees at most Δ and at least n/(ln n)^c leaves is graceful, c > 0 depending on Δ; and with only n^(1−c) leaves if one short path has enough branch nodes. By the method of the [leafy proof](../../notes/proofs/leafy_B_31dec.md), with two of its steps replaced (§1).
* **Towards an exact finish without leaves (Theorem 5; [referee A](../../tools/meet/referee/path_finish_A.md): stands with changed words, now put in):** nodes with two neighbours that are a fixed even distance apart can be matched like waiting leaves. It is a statement about three random sets, not yet about a tree. The theorem for plain leaves is used as it stands (§4).
* **An exact start for a strip (Lemma 6, short proof by hand):** rows of 1, 2, 3, … numbers, joined so that the longest edges all occur once and every number but those of the last row is finished. It is about as wide as the slack rule seems to allow for few leaves (§4.1). Referee A: stands.
* **Bounded number of leaves, all stretches long:** this is Kotzig's conjecture of 1973 (his Remark 13: of each shape, only finitely many trees lack an α-labelling). For *one* long stretch it is his Theorem 6, **Classical**. Layer-by-layer growth cannot do it (§2); blocks filled exactly can.

![left: a path on a block with two holes and its slack; right: a graceful tree of 35 nodes built from three paths, and its linear diagram](../../figures/pathlike.png)

*Left: a path of 15 nodes, ends high 0 and high 4. Right: a real graceful tree, one path attached to the next (§3).*

**Words.**

| handle | plain meaning | example |
|---|---|---|
| low x, high y, place | the number x; the number y steps from the upper end; place = x+y, so length = N − place | N = 9: edge 1–7 joins low 1, high 2, place 3 |
| stretch | a bare path between two nodes that are leaves or branch nodes | a leg of a spider |
| block | consecutive low numbers, consecutive high numbers, consecutive places | low 0–7, high 0–7, places 0–14 |
| hole | a number or place in the block that is taken by something else | |
| edge end, slack | a node with d edges supplies d edge ends of its number; slack(k) = (sum of the k smallest places) − (k cheapest low ends) − (k cheapest high ends) | zigzag path from low 0: slack 0 always |

## 1. A leaf share that tends to 0

*(B) = [the leafy proof](../../notes/proofs/leafy_B_31dec.md); all numbers of sections and lemmas in this part are its numbers.*

> **Theorem 4 (unrefereed).** *For each Δ there are constants c₁, c₂′, C₂ > 0 such that every large enough tree with n nodes, all degrees at most Δ and L leaves is graceful if*
> * **(i)** *L ≥ n/(ln n)^(c₁); or*
> * **(ii)** *L ≥ n^(1−c₂′), and some path with at most n^(1/1000) nodes has at least (n/L)^(C₂) branch nodes.*

(i) needs no condition on the shape. (ii) allows far fewer leaves, but asks for one well-branched path; a tree in which all stretches have about n/L nodes and which is as round as possible does not have one.

*The proof is (B) with δ = L/n no longer constant.* Write σ = L/n. "**Power**" means: at least σ^K or at most σ^(−K), K depending on Δ only. "**Absolute**" means: depending on Δ only. The largest K that occurs is fixed first; then s₀ = ⌈σ^(−K₀)⌉ with K₀ much larger, so that at every scale s ≥ s₀ each gain s^(−b), b absolute, beats every power that occurs.

### 1.1 Constants that become powers

| in (B) | why it is a power or absolute | what must beat it |
|---|---|---|
| λ = σ/8; C_λ, μ_λ (§2.2) | the inner edges have share ≥ ½: their kernels on R are ≥ an absolute constant. Leaf edges have share λ: their kernels are ≥ λ/C. C_λ ≤ C/λ | η = λ³, then ε = η³ (small multiples) |
| Lemma 5, ordinary stage | boundedly many squares of side ωs cover R, for any ε. In a square (T) gives ≥ νs numbers, ν a power. The proof is a chain of boundedly many Cauchy–Schwarz steps | – |
| Lemma 5, last stage | C/ε² squares in a chain. Passing along a chain of J squares multiplies the squared error by at most CJ². So a power | – |
| Lemma 6: e₀, and the correction f, \|f\| ≤ C·e₁, C a power | it must stay below the least kernel λ/C; so e₀ is a power | e₁ = e₀+s^(−1/3), and s^(−a)/κ |
| 1−c and 1−i | 1−i, and 1−c on core numbers: between λ/C and Cλ (h ≤ ω: at 4ω from the ends the leaf density is between λ/C and Cλ times the inner density; η, ε change this little). In the outer zones, where there may be no leaves but those added by hand, 1−c ≥ η/C. So ι ≤ C/η | – |
| lower bound ν of the side tests, up to 90 factors | product of densities U, 1−c, 1−i, all powers | – |
| (∗): chance ≤ C/s | becomes σ^(−K)/s; the counts in 6.4 lose a power against s^(−γ) | s ≥ s₀ |
| Lemma 4, fairness | the errors C/√t₀, C/√s are to be small against σ | t₀ ≥ σ^(−4) |
| Theorem EGJ | D = σ^K·s; it leaves D^(−1/900) | s ≥ s₀ |
| P_F, τ, τ₁ in the last stage | n^c, c absolute | σ ≥ n^(−c₂′), c₂′ so small that n^(−c/200) and P_F^(−1/90) are below σ^K |

The exponents γ, c₂, c₃, c₄, a, c stay **absolute**, given two facts: the walk forgets at an absolute rate (1.2), and errors are multiplied by at most a power over a stage (1.3).

### 1.2 Forgetting in an ordinary stage: the rate is absolute

In Lemma 7 (of (B)) the rate comes from the lower bounds in (D1)–(D3), taken *relative to the normalisers*. Only inner edges occur. At the start of the draw:
* the chance to go from any x in one step to a core number is Σ_{y core}J_I(x, y)/(ϱc(x)), about ∫K_I over core partners divided by 2c(x). It is ≥ an absolute constant: for core x by the limit picture; for x in an outer zone because what was added there by hand goes to core numbers and is most of all there is (η against C_λε);
* the chance to go in two steps from a core number x to a given free x′ of its class with |x−x′| ≤ ωs is at least an absolute constant over s: a factor 1/U(y) in J_I cancels against the share U(y) of numbers y that are there, and the factor 1/U(x′) ≥ 1 only helps;
* each interval of length ωs/8 of core numbers carries an absolute share of π\*.

*Later in the draw* the factors ι enter. ι = 1/A with A(x) = 1−μ(x)c(x), and 1−c is between λ/C and Cλ on the core. So at any one time ι(x)/ι(x′) ≤ C, absolute, for free core numbers x, x′; the same for lengths. (Outer numbers may have a much larger ι; they are only starting points, and the chance to leave them for the core is a (D1) test divided by a core test.) And sums with ι over free elements have the values from the start, by the side tests. So the bounds stay absolute, and so do ν′, k₁ and c₂. ∎

### 1.3 Errors over a stage: at most a power

(B) uses e^(CK₁) in Lemma 8, with K₁ a power now: that would be far too much. *Better:* the mean change of ι(y) in one piece is at most C·e′·(k/m)·c(y)ι(y)·ι(y) plus the ω-terms, C absolute (the law of a node is π(1±Ce′)). In a core test this is averaged with the weights of the test. So the test changes in the mean by at most C·e′·(k/m)·max ι, and max ι ≤ C/(1−μ(1−η/C)), μ the share placed so far. As ∫₀¹ dμ/(1−μ(1−η/C)) ≤ 2 ln(C/η), Gronwall's inequality gives the factor

> exp(C·ln(C/η)) = (C/η)^C, a power. ∎

### 1.4 The last stage: no forgetting is needed

Here a step has length about εn, and to forget one must cross the line: about 1/ε² steps. A piece may have more than n^(1/2) nodes that near to its top. So Lemma 7 is replaced.

**Lemma 5 (one step is enough).** *In the last stage draw the node next to an end node on g with the factor*

> χ_g(y) = ι(|y−g|)/d(|y−g|), d(ℓ) = 1 − P(ℓ ∈ D_R or D₁),

*in place of ι(|y−g|), and add to the tests that must be near 1:*

> (g′) Σ_y c(y)ι(y)χ(y)/m and, for every x ∈ X, Σ_y J_I(x, y)ι(y)ι(|x−y|)χ(y)/(ϱc(x)), for χ = χ_g and χ = χ_gχ_{g′}, g ≠ g′ end nodes.

*Let e be the largest distance from 1 of a core test or a (g′) test. Then at a good time every node of a piece, except the at most two that are drawn with a factor χ, has the law π(1±Ce), C absolute.*

*Proof.* At the start: ι = 1 on Z and 0 outside, and |y−g| is in Z unless it is in D_R ∪ D₁ or was used by an earlier stage. The first happens with chance 1−d, independently for different lengths, so with χ the mean of each sum is what it is without χ, which is 1 by (L). It is right up to σ^(−K)(n^(−1/3)+n^(−a)) by typicality and because only Cn^(1−a) elements were used. (|y−g| = |y−g′| for one y at most.)
*Going down a piece.* Let a node have law π\*·f on free numbers. The next one, drawn without χ, has π\*·f̄, f̄(x) = Σ_yW(x, y)f(y)/Σ_yW(x, y). If f = 1±Ce then f̄ = 1±Ce, with the *same* constant. If the node was drawn at the top with χ_g, f = χ_g/(its mean) and

> f̄(x) = [Σ_yW(x, y)χ_g(y)/Σ_yW(x, y)]/[mean of χ_g],

a quotient of (g′) tests and core tests: 1±Ce. If a node is drawn with χ below a parent on x′, its law is the ordinary one times χ(y)/N(x′), N(x′) the second test in (g′), so N = 1±e; the next step averages χ away in the same way. A piece has at most two such nodes, so C is absolute. ∎

*With this, §6.4 and 6.5 of (B) go through for the last stage* with k′ ≤ 2 and e′ = Ce. The (g′) tests are carried in the same Gronwall step as the core tests: each is a sum of products of at most four factors ι, the mean change of each factor is as in 1.3. So all of them stay within

> (C/η)^C·σ^(−K)(n^(−a)+n^(−γ/2)) ≤ n^(−a/2) of 1.

*The constants of the last stage.* Its error exponents are now c₃ → min(c₃, a/8), and c₄ anew as half of the minimum of that and 1/1000. **There is no circle:** a was chosen after the c₄ of the *ordinary* stages, because kept leaves must outnumber their left-overs. The last stage makes no kept leaves; its left-overs, at most n^(1−c₄), go to the loose sets and the reserve, and c is chosen after this new c₄. The edge between g and its neighbour uses a length of Z with a slightly different chance than ι: these are at most n^(1/2+2γ) lengths, part of the ω-terms. ∎

### 1.5 The start

§4.3 and 4.4 of (B) work word for word once there is a path with at most n^(1/1000) nodes, K = 100Δs₀² of them branch nodes: T and |W| are then at most n^(1/500), T₁ ≤ n^(1/100), and what (B) says for "constant" is used only as: small against δn/|W| (the component X₀), and T ≤ T₁^(1/4). Take the path as near to minimal as possible, as in (B). In case (ii) this is the assumption, with C₂ = 2K₀+1. (q and its neighbours cut the path into at most two parts, and one of them has half of its branch nodes; and the leaf share of X₀ does not depend on where the path lies.)

*In case (i)* Lemma 4′ gives it. Let R be the tree of leaves and branch nodes, with at least σn nodes; cut the at most n/C₁ stretches with more than C₁ inner nodes; one part has at least σC₁/2 nodes of R. With C₁ = 2Δ^(K+3)/σ it contains a path with K branch nodes, and this has at most (K+1)(C₁+1)+1 nodes. That is at most n^(1/1000) if K ≤ ln n/(2000 ln Δ), say; and K = 100Δσ^(−2K₀) up to rounding, so this holds for σ ≥ (ln n)^(−c₁) with c₁ < 1/(2K₀) and n large. ∎

### 1.6 Why not all L ≥ n^(1−c) this way

I first thought that the start could do without branch nodes: random short path pieces, and lone edges for places left over. **This Fails,** by the slack rule of §2. Let vertex-disjoint paths of p nodes each cover the places 0, …, t−1. They have t/(p−1) more nodes than edges, and every such end costs slack. Even with all ends on the largest numbers, t is at most

| p | 2 | 3 | 4 | 6 | 10 | 20 |
|---|---|---|---|---|---|---|
| largest t | 1 | 2 | 6 | 20 | 72 | 342 |

([`slack_check.py`](slack_check.py), [output](slack_check.out)), so about p². In the round tree with stretches of g = n/L nodes, a scale between g and g^(K₀) sees only a few branch nodes per √s nodes. *The outermost part of such a tree is itself a tree with few leaves.* **So part 1 below (i) is not easier than part 2; its missing piece is a start, not a large-scale argument.**

## 2. Fewer leaves: why growth in layers stops, and what replaces it

**Lemma 1 (slack).** *Let edges with places z₁ ≤ z₂ ≤ … be placed. For every k: slack(k) ≥ 0, and slack = 0 at the last edge.*
*Proof.* The first k edges use k low ends and k high ends, and their places add up to the sum of these. The k cheapest ends of each side cost no more. At the last edge all ends are used. ∎

**Lemma 2 (slack comes from branch nodes only).** *In a graceful labelling of a tree with L leaves, slack(k) ≤ (L−1)k/2 for all k.*
*Proof.* The k smallest places are 0, …, k−1, sum k(k−1)/2. If every number supplies at most two ends, the k cheapest of a side cost at least Σ_{i<k}⌊i/2⌋, twice this is at least k(k−1)/2 − k/2. The ends beyond two at a node are L−2 in number (Σ(deg−2) over the nodes of degree ≥ 3 is L−2). Without e of them on one side the cheapest k−e of the others remain, and Σ_{i<k−e}⌊i/2⌋ ≥ Σ_{i<k}⌊i/2⌋ − ek/2. ∎

*What it means.* A stage of the leafy proof ends with a soft edge of width about εs; that costs slack of order ε²s² at level s. By Lemma 2 the slack is at most Ls/2. So with L leaves a soft edge at level s has width at most about √(Ls), and with bounded L about √s. This is the same limit as in [Theorem 2 on offsets](../../notes/proofs/offsets_B_31dec.md), now at every level and not only in total. *A stage that forgets by spreading does not exist here.*

**The slack of a whole tree.** If a tree has an α-labelling, then with t = k+1, a branch node of degree d on number c and a leaf on number ℓ (each counted from its own end)

> slack = t/2 + ½Σ_branch (d−2)(t−2c)₊ − ½Σ_leaf (t−2ℓ)₊, up to about L.

(Each number supplies two ends at the levels around 2c, one more or one less shifts all later ends by ½.) *Checked* on 200 trees of §3 with 2 to 4 leaves: difference at most 3. So **branch nodes belong far out and leaves further in**, and at the end it must be 0: *the numbers of the leaves add up to about N/2 plus Σ(d−2)c.* An edge between number x and number y that the filling paths do not use costs them a dip of depth ½|x−y| at level x+y.

**How holes work.** Each place hole raises all later places by 1: from there on the slack grows by 1 per edge. Each number hole makes it fall by 1 per edge, each path end by ½. So *every number hole must be paid for by a place hole at an earlier level*, and the two ends of the path pay for the last place hole. This is the bookkeeping for a plan: put the few branch nodes and a few single edges (the *skeleton*) anywhere such that the slack stays ≥ 0, and let long paths fill the rest.

**The coarse test.** *Expected before the first run:* with few holes, nearly all cases allowed by the two rules for the whole block (sum of the two ends; sum of squares) can be filled from about 15 nodes on. **Wrong:** at 22 numbers with 2 and 3 holes 0 of 17 could. The rule at *every* level is the right one:

| numbers | holes: numbers, places | pairs of ends with slack ≥ 0 | filled | with slack < 0, filled all the same |
|---|---|---|---|---|
| 6+6 | 0, 1 | 54 | 54 | 0 of 46 |
| 8+8 | 0, 1 | 48 | 48 | 0 of 60 |
| 8+8 | 1, 1 | 234 | 215 | 0 of 50 |
| 8+8 | 1, 2 | 42 | 42 | 0 of 95 |
| 8+8 | 2, 2 | 223 | 184 | 0 of 113 |
| 8+8 | 2, 3 | 69 | 60 | 0 of 136 |
| 11+11 | 1, 2 | 24 | 23 | not run |
| 11+11 | 2, 3 | 101 | 98 | not run |
| 11+11 | 3, 4 | 25 | 22 | not run |
| 14+14 | 2, 3 | 33 | 23 | not run |

*For which holes not, although slack ≥ 0?* Mostly where the slack is 0 at a fifth or more of the levels: there the filling is forced and falls apart into short blocks. One stubborn pattern has small slack only: 14+14, holes low 10, high 11, places 18, 21, 27: no pair of ends works. (Random patterns, few of them: the hole patterns are not independent of each other.)

> **Conjecture H.** *There is a constant C such that a bare path fills every block with h holes if the slack is ≥ 0 everywhere, and ≥ C(h) except within C(h) levels of the start and the end.* (Evidence: the table; the constant is not measured.)

## 3. A class that comes out exactly: longer and longer paths

**Proposition 3.** *Start with a path. Again and again attach a new path of m nodes by an edge from its end to any node v of the tree D built so far. If each time m ≥ 2|D| and m is not 1 more than a multiple of 4, all trees so made have an α-labelling, so they are graceful.*
*Proof.* Keep: D uses low 0, …, A−1, high 0, …, B−1 and places 0, …, A+B−2. Say v is on low x. The new path gets the next block: ⌈m/2⌉ high and ⌊m/2⌋ low numbers, and the places A+B, …, A+B+m−2 for its own edges. The place A+B−1 is left for the edge to v; so the end of the new path must be on high B+f, f = A−1−x. Now f ≤ |D|−1 < m/2. A path of m nodes with an α-labelling whose end has number f on the larger side exists for every f, except for m = 4f+1 (**Classical**: Kotzig 1973, Theorem 4; Cattell 2007). The same if v is high. ∎

*Checked:* 300 random builds, all graceful; the paths with given start for all m ≤ 24 (the exceptions are exactly m = 4f+1, m ≥ 5). *Credit:* the joining is Kotzig's Lemma 5, and the statement is routine from his results. It is here because it is the pattern: **the only condition is that the new path is long enough to reach back to v**, f < m/2.

*What stops it:* a spider with many equal legs. The centre sinks to depth about half of everything placed after it, and the next leg is too short to reach back. There an edge must go to a number far ahead, a hole in a later block. That is §2.

## 4. The exact finish without leaves

**Idea.** Let a node with two neighbours be the last to get its number. If its neighbours are on c−h and c+h and it goes on y, it uses the two lengths r−h and r+h with r = |y−c|, *on whichever side y lies.* So it behaves like a leaf waiting at c, with the "length" r.

![a graceful tree of 36 nodes with two leaves; four nodes in orange are placed last](../../figures/path_finish.png)

*A real tree ([`path_finish.py`](../figs/path_finish.py)). h = 1. Node 8 lies between 27 and 29: c = 28, r = 20, lengths 19 and 21.*

**Which r.** Two values r that differ by 2h would use the same length. Call r *good* if 4h ≤ r and r mod 4h lies in [0, 2h). Then **the pairs {r−h, r+h} of the good r are disjoint, and together they are all lengths from 3h on**: r−h mod 4h runs over [3h, 4h) and [0, h), r+h over [h, 3h). *(Checked for h ≤ 7.)*

> **Theorem 5 (one referee).** *Let n be large, N = n−1, h = ⌊n/1000⌋, H₀ = ⌊N/2⌋, n^(−c/200) ≤ τ ≤ ½, c = 10^(−6). Let E be the set of pairs (a, y), a ∈ [h, N−h], y ∈ [0, N], for which |a−y| is good and at most H₀; d(a), d(y), d(r) is the number of pairs of E with centre a, with number y, with |a−y| = r. Choose independently a ∈ A with probability τd(a)/(2n), y ∈ Y with τd(y)/(2n), r ∈ D with τd(r)/(2n). With probability 1−o(1) these sets pass the tests (S1)–(S4). If they do, and |A| = |Y| = |D| and ΣA+ΣY+ΣD is even, then A can be matched to Y so that the lengths |a−h−y|, |a+h−y| of the pairs are exactly the r−h and r+h, r ∈ D, each once.*

*This matches A, Y, D as sets. In a tree a±h are numbers of placed nodes, so they must lie outside Y; that a placing delivers such sets is **not shown**, and conditioning on it is not harmless (referee A). Waiting nodes also have to be sprinkled in short runs, so their centres are not independent.*

*Proof.* Matching A to Y with |a−y| running over D is what [Theorem 1 of the finish](../../notes/proofs/switches_B_31dec.md) does; it needs (S1)–(S4) there. H is the set of triples present with (a, y) ∈ E, w = (2n)²/(τ²d(a)d(y)d(|a−y|)). All d are between n/50 and 2n: every element has a range of at least N/4 for a second one, and good values are half of every interval of length 4h. So 1/(Pn) ≤ w ≤ P/n.

*(S1).* For a slot a the mean is Σ_y 1/d(a) over its pairs in E: 1. The same for numbers and lengths. Concentration as there. *(This is why the chances are proportional to d; the three means are equal, |E|τ/(2n).)*

*(S2)–(S4).* As there, it is enough to have a constant share of the parameters for which all candidates are *in range*; now slots must be in [h, N−h] and lengths good. We take the ranges of §6 there and lose at most 2h at the ends of a range. It remains to see that the lengths are good for a constant share. Parities do not matter for this: h is large, so even and odd values are equally spread mod 4h.

* *(S2).* One length must be good: half of the range. If the given element is a length, it is good already.
* *(S3).* The lengths among p, q, e, f, f′ must be good. In the first row of the table these are q and \|u−p\|: conditions on two different free parameters, a share ¼. In the second row \|u−p\|, \|u′−q\| and \|p−q\|. For the first two choose r₁, r₂ good and p = u±r₁, q = u′±r₂. Mod 4h, r₁−r₂ (or r₁+r₂) has a density that is a triangle spread over the whole circle, so \|p−q\| is good for a share of at least ¼ of them. In the third row \|u−p\| and \|p−q\|, in the fourth \|p−q\| alone: conditions with a free parameter each.
* *(S4).* Let v₁, …, v_k be given, k ≤ 40, and take the pair from the ranges there. The length z of a triple must be good: true if the v_i are lengths, and half of the pairs otherwise. For each i we need a constant share of values t ∈ T for which \|t\| and \|g_i+t\| are both good, g_i = (z−y+a)/2. *For different i the values t are chosen separately.* The good residues are half of the circle mod 4h. The set of t with both good has share at least (distance of g_i from one bad residue)/(4h): the bad residue is 2h if g_i+t > 0 and 0 if g_i+t < 0 (with t > 0; for t < 0 mirror this). So we ask that g_i has distance at least h/1000 from 0 and 2h mod 4h. When the pair varies, each g_i is evenly spread mod 4h (a free number or slot enters with factor ½, and 4h is small against its range). So for each i at most a share 1/500 of the pairs is lost, for 40 of them at most 2/25. The rest is a constant share.

So (S1)–(S4) hold with probability 1−o(1), and Theorem 1 there gives the matching. Two neighbours c±h and y are different as r ≥ 4h, and the lengths are different as the pairs are disjoint. ∎

*What a program can say.* Nothing about large n. At n = 60 and 90 with 8 to 18 waiting nodes the search finds an exact finish rarely (2 of 160 random cases), for ordinary waiting leaves at the same sizes also rarely (11 of 160): too few combinations ([output](path_finish.out)). My guess before the run ("nearly always from 12 on") was **wrong**. The theorem rests on the argument alone.

**What is left over from an earlier step:** *withdrawn.* A sketch stood here for removing single left-over lengths two at a time. It did not count the numbers that are used and set free on the way (referee A), so it does not follow.

## 4.1 The widening: a fan, exact and by hand

![left: the fan, rows of 1, 2, 3, … numbers; middle and right: a real graceful tree of 28 nodes with three leaves that contains the first two paths of the fan](../../figures/path_fan.png)

*Rows of 1, 2, 3, … numbers, by turns low and high. In each row of 1, 3, 5, … numbers the middle node turns: both its edges go down. Right: the fan's 12 edges are the 12 longest of a real graceful tree.*

> **Lemma 6 (the fan; referee A: stands).** *For every J there are J vertex-disjoint paths that use each of the places 0, …, 2J(J+1)−1 exactly once, the high numbers 0, …, J(J+1)−1 with two edges each, the low numbers 0, …, J²−1 with two edges each, and of the 2J+1 next low numbers all but the middle one with one edge each.*

*Proof.* Row i (i = 0, 1, …, 2J) has i+1 numbers: the next free ones, low for even i, high for odd i. For h = 1, …, J let rows 2h−2, 2h−1, 2h start at low a = (h−1)², high b = h(h−1), low c = h². For 0 ≤ i < h take the edges

| from row 2h−2 to 2h−1 | place | from row 2h−1 to 2h | place |
|---|---|---|---|
| low a+h−1+i, high b+i | a+b+h−1+2i | high b+i, low c+h+1+i | b+c+h+1+2i |
| low a+i, high b+h+i | a+b+h+2i | high b+h+i, low c+i | b+c+h+2i |

*Places.* a+b+h−1 = 2h(h−1), so the first two lists fill 2h(h−1), …, 2h(h−1)+2h−1. And b+c+h = 2h², so the last two fill 2h², …, 2h²+2h−1. The next h starts at 2h(h+1) = 2h²+2h. ∎(places)
*Edges at a number.* Row 2h−2 has the 2h−1 numbers a, …, a+2h−2; the lists use a+h−1, …, a+2h−2 and a, …, a+h−1: each once, the middle one a+h−1 twice. Row 2h−1 has b, …, b+2h−1: each once upwards, once downwards. Row 2h has c, …, c+2h: c+h+1, …, c+2h and c, …, c+h−1: each once, except the middle one c+h; that one gets its two edges from the next h.
*Paths.* Every number has at most one edge to the row above. So there is no cycle, and each path has exactly one turning node: J in all. ∎

*Checked* for J ≤ 40 ([`path_fan.py`](../figs/path_fan.py), [output](path_fan.out)). The rows were found by a search over row sizes; the formulas and the proof are by hand.

**Why this is the right shape.** After T = 2J(J+1) places the last row is about √(2T) numbers wide. That is about as wide as the slack rule seems to allow for boundedly many leaves (Lemma 2 bounds the slack, not directly a width). It exists at *every* size. So a plan for a large tree can begin with T = n^c places: then the strip is already about n^(c/2) wide, and no step has to be made at constant size. All pieces of the fan are bare paths of at most 4J+1 nodes; one long stretch can take them all, if later edges join them in one order; [`WEAVE.md`](WEAVE.md) does this.

## 4.2 The plan now, for a bounded number of leaves

*Spiders with equal legs* are **Classical** (Bahls, Lake, Wertheim 2010: legs that differ by at most 1). For *any shape with all stretches at least αn nodes* (α > 0 fixed, n large; Kotzig's Remark 13 in proportion):

1. **Start:** the fan with n^c places. *Done (Lemma 6).*
2. **Skeleton:** all branch nodes just after the fan, at depth o(n); all L leaves at numbers near N/(2L). By the formula of §2 the slack rises with slope (L−1)/2 up to level N/L, to about (L−1)N/(2L), and then falls with slope ½ to about 0 at the end. So it is ≥ 0 at every level, *for every shape.* *(A computation with the formula; exact numbers not fixed.)*
3. **The strip:** window by window, by the method of the leafy proof. The two places of a number x are 2x plus two independent offsets from a law with slowly varying width; any such law, symmetric about 0, uses all numbers and places evenly. What a window leaves over goes to the next one. *Not written. New points: a strand moves at random within the strip and must still have the right number of nodes when it reaches its leaf; the pieces of the fan must be joined in a prescribed order.*
4. **The end:** a last window in the middle, finished by Theorem 5. *Not written: that the strip delivers what Theorem 5 asks for, and what to do about the narrowing at the end, where the slack falls to about 0.*

*Steps 3 and 4 turned out not to be needed.* With L−1 leaves near the beginning and one near the end, rows of constant width suffice, and everything is exact: [`WEAVE.md`](WEAVE.md). The plan above is kept as an alternative; Theorem 5 is not used there.

## 5. Prior work

Kotzig, *On certain vertex-valuations of finite graphs,* Utilitas Math. 4 (1973): Lemma 5 (joining), Theorem 4 (ends of a path), Theorem 6 (one edge lengthened), Remark 13 (the conjecture). Cattell, Discrete Math. 307 (2007). Up to four leaves: Huang, Kotzig, Rosa 1982. Equal subdivision of a graceful tree: Burzio, Ferrarese 1998. Seven-edge word: [Liu](https://arxiv.org/abs/2612.24069), Lemma 6.2. A path attached to a graceful graph: [Shan, Zhong](https://arxiv.org/abs/2605.14295), Theorem 2. Two more web searches today found no result on trees with a bounded number of long stretches. Equal legs: Bahls, Lake, Wertheim, Involve 3 (2010), quoted from the survey. The methods behind Theorem 4 are those credited in (B): Adamaszek, Allen, Grosu, Hladký; Ehard, Glock, Joos; Montgomery. The slack rule is of the same kind as the degree conditions of Landau and of Gale and Ryser; not found for labellings in our notes.

## 6. For the referee

* **§4.1, Lemma 6:** half a page, complete. Two web searches (31 Dec 2026) did not find it; nearest: triangular trees with α-labellings (Barrientos 2020, [EJGTA](https://ejgta.org/index.php/ejgta/article/download/1036/pdf_143)), rows of 1, 2, 3, … nodes but one tree on a full block, seen in summary only.

0. **§4, Theorem 5:** (S4) with the good residues, and (S3), second row.
1. **1.4, Lemma 5:** that one step averages χ away, and that the constants of the last stage are not circular.
2. **1.2:** the forgetting rate of an ordinary stage does not depend on λ.
3. **1.3:** the factor (C/η)^C in place of e^(CK₁); are all tests averages in this sense?
4. **1.1:** the table claims that (B) uses each constant only through a power. I went through (B) section by section; I did not rewrite it line by line.
5. **1.5:** the place where |W| and T are no longer constants.
