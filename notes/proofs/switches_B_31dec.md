# The finish with plain leaves (reader B, 31 Dec 2026)

First version [`SWITCHES.md`](../../src/blurred/SWITCHES.md) · [referee A](../../tools/meet/referee/switches_A.md) · own check [`check.py`](check_switches_B/check.py) · status: not set here.

## 0. The result

Take a tree and give a number to every [node](../../GLOSSARY.md#node) except m [leaves](../../GLOSSARY.md#leaf). m numbers and m lengths are still free. **If the free numbers, the free lengths and the places where the leaves wait are evenly spread, and one parity condition holds, then the leaves can be placed so that every number and every length is used exactly once** (Theorem 1). "Evenly spread" is four kinds of counts, (S1)–(S4). Random sets pass them (Theorem 2). Plain leaves are enough; no node with many leaves is needed.

m may be n^(1−c′) for a small fixed c′ > 0, or more. This settles Statement F of [`NO_STARS.md` §5](../../src/blurred/NO_STARS.md). It says nothing yet about whole trees: that a placing of the rest of a tree delivers (S1)–(S4) is open ([`NO_STARS.md` §6](../../src/blurred/NO_STARS.md), gaps 2 and 3).

![one switch in a tree of 17 nodes, both ways](../../figures/switches.png)

*One switch. Left: a [graceful labelling](../../GLOSSARY.md#graceful-labelling), three leaves coloured. Right: the red leaf is gone, and the blue and orange leaf have changed numbers. Number 7 and length 6 are now free; everything else is still used once.*

**Method and credit.** Absorption (a small flexible part, set aside first, takes in what a random matching leaves over), with the sparse pattern of Montgomery as used by Kwan for matchings in random triple systems. The random matching is a theorem of Ehard, Glock and Joos. Worked out here: the switch for differences on an interval, its parity bookkeeping, and the exact correction of the weights (Lemma 2).

**What changed against the first version.** The argument did not change. Built in: referee A's constants in (F-c) (12h² for 8h², 16h for 8h); his remark that the old condition (S0) follows from (S4), so it is no longer assumed; the corrected range of m; two leaves at one number in (S3); one outcome of the thinning is fixed before the matching theorem is used. My own: a shorter sum in Lemma 2, step 2, explicit constants in step 3, and Theorem 2 with the counts of t and of pairs taken one after the other.

## 0.1 Words

| handle | plain meaning | example (picture) |
|---|---|---|
| slot a | a waiting leaf whose neighbour has number a | red leaf: slot 3 |
| element | a slot, a free number or a free length; these are its three *kinds* | |
| part | all elements of one kind: A (slots), Y (numbers), D (lengths) | |
| triple {a, y, l} | slot a may take number y, with length l = \|a−y\| ≥ 1 | {3, 1, 2} |
| value | the number a, y or l of an element. Two leaves may have the same value | |
| representative | one fixed leaf for each value in A; in Y and D every element | |
| even, odd element | by its value. In every triple a+y+l is even | |
| switch | six private elements that can be used up with or without three given ones | private: slots 2, 6, numbers 1, 8, lengths 1, 2; given: slot 3, number 7, length 6 |
| flexible set F | even elements, of which any h in each part may be taken away | |
| reserve Q | F and everything prepared for it | |
| class | the elements of one part with one parity (six classes) | |

## 1. The switch

Let a, y, z be a slot, a number and a length with a+y+z even, and t ≠ 0 an integer. Put

> a₁ = (a+y−z)/2, y₂ = (a+y+z)/2, y₁ = a₁−t, a₂ = y−t, g = (z−y+a)/2.

| | edges | lengths |
|---|---|---|
| without a, y, z | a₁–y₁, a₂–y₂ | \|t\|, \|g+t\| |
| with a, y, z | a–y₁, a₂–y, a₁–y₂ | \|g+t\|, \|t\|, z |

*Check.* a₁−y₁ = t; a₂−y₂ = y−t−(a+y+z)/2 = −(g+t); a−y₁ = (a−y+z)/2+t = g+t; a₂−y = −t; y₂−a₁ = z. ∎

So the private elements a₁, a₂, y₁, y₂, |t|, |g+t| are used up either way. Note g = a−a₁. Given a, y, z the values a₁, y₂ are forced and only t is free.

## 2. The two theorems

n is large, numbers lie in [0, n−1], lengths in [1, n−1]; **c = 10^(−6), P = n^c**. Given are

* m ≥ 1 waiting leaves, at most P of them at any one number (each leaf is its own slot; A is the set of slots);
* a set Y of m free numbers and a set D of m free lengths;
* a weight w ≥ 0 on the triples, depending only on the values. H is the set of triples with w > 0, and on H we have 1/(Pn) ≤ w ≤ P/n.

So m ≤ n. As w depends on values only, a leaf in a triple of H may be exchanged for another leaf with the same value. **All numbers of ways below are counted with representatives only**; the given elements v, u, u′ may be any elements.

**Switchable.** {a, y, z} is switchable if a+y+z is even, a₁ ≠ a, y₂ ≠ y, and for at least n/P values t all five edges of the table are triples of H.

* **(S1)** For every element v: Σ_{e ∋ v} w(e) = 1 ± P^(−10).
* **(S2)** Every even element lies in at least n/P triples of H with three even elements.
* **(S3)** For any two different odd elements u, u′ (also two leaves at one number) there are at least n²/P triples {p, q, e} ∈ H, p and q odd, e even, each with two even elements f, f′ (its *links*) such that {u, p, f} ∈ H, {u′, q, f′} ∈ H and e, f, f′ are different.
* **(S4)** Let v₁, …, v_k (1 ≤ k ≤ 40) be elements of one part with different values and the same parity. Choose a parity for each of the two other parts so that the sum with the v_i is even. Then at least n²/P pairs from the two other parts, of these parities, form a switchable triple with *each* v_i.

**Theorem 1.** *For n large: if (S1)–(S4) hold and ΣA+ΣY+ΣD is even, the leaves can be matched to Y so that the lengths |a−y| are exactly D, each once.*

The parity condition is necessary, as every triple has an even sum.

*Remark (smaller c).* Theorem 1 holds for every fixed c with 0 < c ≤ 10^(−6), P = n^c, with "n large" depending on c. The proof uses the size of c only through upper bounds (12c < κ, 4c < κ, 2κ+3c < 1/1000, (1−c)/900 > 0.0011, and fixed powers of P being small against fixed powers of n), and otherwise only that P → ∞. (Added by the [fresh reader of Theorem V](vanishing_fresh_31dec.md), who went through the proof for this.)

**Theorem 2.** *Let N = n−1, H₀ = ⌊N/2⌋, let g(x) be the number of y ≠ x in [0, N] with |x−y| ≤ H₀, and G(l) = 2(n−l). Let n^(−c/200) ≤ τ ≤ ½. Choose independently: x ∈ A with probability τg(x)/n (one leaf at each), x ∈ Y with probability τg(x)/n, for 0 ≤ x ≤ N; and l ∈ D with probability τG(l)/n, for 1 ≤ l ≤ H₀. With probability 1−o(1) these sets have the property: if |A| = |Y| = |D| and ΣA+ΣY+ΣD is even, the leaves at A can be matched to Y with lengths exactly D.*

**(S0), a consequence of (S4).** *Each of the six classes has at least n/P values; so m ≥ 2n/P.* Take any v ∈ Y as a list of one. For either parity of A there is a fitting parity of D and the reverse, and (S4) gives n²/P pairs in a class of A times a class of D. Each class has at most n values, so each has at least n/P. Starting from v ∈ A gives the classes of Y. ∎

**Three simple bounds.**

* **(B1)** Two elements lie together in at most 2P triples, and in at most 2 if the third is a representative. (The third value has at most 2 possibilities.)
* **(B2)** An element lies in at most 2n triples, all leaves counted. (For a length l: each of the m ≤ n leaves has at most 2 numbers at distance l.)
* **(B3)** Fix v_i in (S4). A given element is one of the pair, or a₁, or y₂, for at most n pairs in each of these roles: the pair has two free parameters and the role fixes one linear equation. For a fixed triple {a, y, z}, a given element is among a₂, y₁, |t|, |g+t| for at most 4 values t.

**Quoted results.**

**Theorem EGJ** (S. Ehard, S. Glock, F. Joos, *Pseudorandom hypergraph matchings*, [arXiv:1907.09946v1](https://arxiv.org/abs/1907.09946), Theorem 1.2, p. 3). *Let δ ∈ (0,1), r ≥ 2, ε = δ/(50r²). There is Δ₀ such that for all Δ ≥ Δ₀: let 𝓗 be an r-uniform hypergraph with maximum degree ≤ Δ, any two vertices together in at most Δ^(1−δ) edges, and at most exp(Δ^(ε²)) edges; let 𝓦 be a set of at most exp(Δ^(ε²)) weight functions on the edges. Then there is a matching M with ω(M) = (1 ± Δ^(−ε))·ω(E)/Δ for all ω ∈ 𝓦 with ω(E) ≥ max ω·Δ^(1+δ).* Used with r = 3, δ = ½, so ε = 1/900. 𝓗 need not be nearly regular.

**Lemma M** (R. Montgomery, [arXiv:1405.6559v2](https://arxiv.org/abs/1405.6559), Lemma 2.8, p. 4; in the form below M. Kwan, [arXiv:1611.02246v5](https://arxiv.org/abs/1611.02246), Lemma 5.3, p. 16). *For every large h there is a bipartite graph R with sides X and Y* ⊔ *Z, |X| = 3h, |Y*| = |Z| = 2h, and maximum degree at most 40, such that after removing any h vertices from Z there is a perfect matching.*

Also the inequalities of Chernoff and of McDiarmid (if independent choices i change X by at most c_i, then P(|X−EX| ≥ s) ≤ 2exp(−2s²/Σc_i²)); these are textbook results.

**Plan.** **κ = 1/4000, h = ⌈n^(1−κ)⌉.** (1) Set aside F and its switches (§3). (2) Correct the weights so that the rest is *exactly* regular (§4). (3) A random matching leaves at most n^(1−1/1000) elements over in each part; F takes them in (§5). (4) The switches use up the rest of F. The exponents: 1−1/1000 = 0.999 < 1−2κ = 0.9995 < 1−κ = 0.99975, and powers of P up to P^40 change them by at most 0.00004. "O" hides absolute constants.

## 3. The reserve

**F¹.** In each part, take each even representative independently with probability (h+n^0.6)/(number of even values in the part). By (S0) this is at most 2hP/n, and it is at least h/n. The number taken has mean h+n^0.6; with probability 1−o(1) it lies between h and h+2n^0.6. Throw away some so that exactly h are left. Then with probability 1−o(1):

**(F-a)** *every even v has at least h²/(2nP) pairs f, f′ ∈ F¹ with {v, f, f′} ∈ H.* By (S2) the mean before throwing away is at least (n/P)(h/n)² = h²/(nP). One element of F¹ is in at most 2 pairs (B1). McDiarmid with at most 3n choices: a deviation of n^0.6 has probability at most 2exp(−n^0.2/6). Throwing away costs O(n^0.6). And h²/(nP) ≥ n^(1−2κ−c).

**(F-b)** *for all odd u ≠ u′ at least h²/(4P) triples of (S3) have both links in F¹ and e ∉ F¹.* For each pair u, u′ fix n²/P triples and for each the two links. e, f, f′ are different, so the mean is at least (n²/P)(h/n)²(1−o(1)). One element f is first link for at most 2 values p, so for at most 2·2n triples (B2); the same as second link; and it is e for at most 2n. So it changes the count by at most 10n. A deviation of n^1.6 has probability at most 2exp(−n^0.2/150). Throwing away costs O(n^1.6), and h²/P ≥ n^(2−2κ−c).

There are at most 9n² pairs u, u′, so all this holds at the same time.

**F².** h disjoint triples of H with three even representatives, chosen one after the other, each uniformly from those disjoint from everything chosen before. By (S0) and (S2) there are at least n²/P² such triples in all, and each chosen element spoils at most 2n. **F = F¹ ∪ F²** has 2h elements in each part.

**The pattern.** There are three pieces, one for each part. We describe the one for D; the others are the same with the parts exchanged. Let R be the graph of Lemma M, with Z = F ∩ D and with Y* a set of 2h further even lengths, chosen at random. For each x ∈ X choose a pair (a_x, y_x) of an even slot and an even number that forms a switchable triple with every neighbour z of x in R. There are at most 40 neighbours, all even and with different values, so (S4) applies. Then for each edge xz of R choose a value t, and with it a switch for {a_x, y_x, z}.

All choices (F², then the three pieces) are made one after the other, each uniformly at random from the choices whose *new* elements are representatives, different from each other and from everything chosen before. New are, for x: a_x, y_x and a₁, y₂ for each neighbour z (at most 82 elements); for xz: a₂, y₁, |t|, |g+t|.

*The size.* In each part: 2h from F, 2h from the piece's own Y*, 3h from each of the two other pieces, and 2 for each of at most 3·120h switches: at most 730h. So |Q| ≤ 2190h.

*There are always enough choices.* By (B3) elements chosen before spoil O(hn) pairs, against n²/P, and O(h) values t, against n/P; and h = O(n^(1−κ)). It remains that new elements may coincide with each other.

* For x: the a₁ for different neighbours are different, and so are the y₂. Also a₁ ≠ a and y₂ ≠ y, by the definition of switchable. If a₁ or y₂ equals another member of the list, it was chosen before and is counted above. So nothing more is lost.
* For xz: only |t| = |g+t| is possible. As g = a−a₁ ≠ 0, this is the one value t = −g/2. That a₂ or y₁ or a length equals one of a, a₁, y, y₂, z is counted above.

So the choices number at least n²/(2P²) (triples of F²), n²/(2P) (pairs), n/(2P) (values t and members of Y*). ∎

**What the pattern does.** *If any h elements of F are taken away in each part, the rest of the reserve can be matched exactly.* In the piece for D, remove the h lengths from Z. R then has a perfect matching. For a matched edge xz use the switch *with* a_x, y_x, z; for every other edge of R the switch *without*. Then each a_x, y_x is used once, each member of Y* and each remaining z is used once, and so is every private element. ∎

Each part has equally many elements in the reserve: a piece has 4h in its own part and 3h in each of the others, counting its share 2h of F; and a switch has 2 in each part.

**(F-c)** *With probability 1−o(1): for all odd u ≠ u′ at least h²/(8P) of the triples in (F-b) avoid the whole reserve.*

*Proof.* Fix F¹ with (F-b), and u, u′. Let 𝒯 be the set of triples {p, q, e} whose links f, f′ are in F¹.

*(i) |𝒯| ≤ 12h².* p is the third element with u and some f ∈ F¹, q with u′ and some f′ ∈ F¹, and F¹ has h elements of each kind. If u is a slot or number, p is a length for at most h values (f of the other kind), and of the other kind for at most 2h (f a length). If u is a length, p is a slot for at most 2h and a number for at most 2h values. p and q have different kinds. e has 1 value if {p, q} is a slot and a number, otherwise at most 2. So: u, u′ both slots or both numbers: 2·(2h·h·2) = 8h². Both lengths: 2·(2h·2h) = 8h². A slot and a number: 2h·2h+2·(2h·h·2) = 12h². A length and a slot or number: 2h·2h+2h·h·2+2h·h·2 = 12h².

*(ii) One element is in at most 16h triples of 𝒯.* As p: then at most 4h values q and 2 of e, so 8h. As q: 8h. As e: at most 4h values p, then at most 2 of q, so 8h. An odd element can be p or q, an even one only e.

*(iii)* After F¹ there are at most 3·(2h+3h+120h)+h = 376h choices. Whatever happened before, a given element is added in one choice with probability at most P³/n for n large. For a pair: at most 82 roles with n pairs each (B3), against n²/(2P). For a value t: 4, against n/(2P). For Y*: 1, against n/(2P). For F²: 2n, against n²/(2P²).

*(iv)* Elements added after F¹ are not in F¹, so a triple of 𝒯 is lost only through p, q or e. The mean loss in one choice, given the past, is at most 12h²·3·P³/n. All together this is at most 376h·36h²P³/n = O(h³P³/n), which is o(h²/P) because 4c < κ. The loss in one choice is at most B = 82·16h = 1312h.

*(v)* Let 0 ≤ X_j ≤ B be the losses, with means at most μ_j given the past. As e^x ≤ 1+(e−1)x on [0, 1], E(exp(X_j/B) | past) ≤ exp(1.72μ_j/B). So P(ΣX_j ≥ 1.72Σμ_j+λ) ≤ exp(−λ/B). With λ = h²/(16P) the exponent is h/(20992P). So outside a set of probability exp(−h/(20992P)) the loss is at most o(h²/P)+h²/(16P) < h²/(8P). There are at most 9n² pairs u, u′. ∎

Fix a reserve Q with (F-a), (F-c). Let V′ = (A ∪ Y ∪ D) ∖ Q, with parts A′, Y′, D′, and H′ the triples of H inside V′. **The three parts of V′ have the same size.**

## 4. Correcting the weights exactly

Taking Q away changes the sums in (S1) by up to about n^(−κ). A matching would then leave about |Q| elements over, more than F can take in. The remedy:

**Lemma 1.** *There are weights x(e) on H′ with ½w ≤ x ≤ (3/2)w and Σ_{e∋v} x(e) = 1 for every v ∈ V′.*

For a function f on V′ and e = {a, y, l} put s(e) = f_a+f_y+f_l, and 𝓠 = 𝓠(f) = Σ_{e∈H′} w(e)s(e)². Call f *trivial* if it is constant on each part and the three constants add up to 0. Then 𝓠 = 0.

**Lemma 2.** *There is an absolute constant C with ‖f−k‖₂² ≤ C·P⁵·𝓠(f) for some trivial k.*

*Proof.* (S0), and (S4) for lists of one or two elements, hold in V′ with 2P in place of P: a pair is lost only if one of its elements, a₁ or y₂ is in Q, which happens for O(|Q|n) pairs; and for each triple only O(|Q|) values t are lost. If a representative is in Q, its value counts as lost.

*Step 1: from triples to switchable triples.* Let 𝒢 be the set of triples g = {a, y, z} in V′ (a any leaf) that are switchable inside V′, with at least n/(2P) values t; here a₁, a₂, y₁, y₂ are representatives. Put s(g) = f_a+f_y+f_z. By the table, s(g) is the sum of s(e) over the three edges "with", minus the sum over the two "without". So s(g)² ≤ 5·(sum of the five s(e)²) for each of these t.

How often does one e ∈ H′ occur? There are m ≤ n leaves in all.

| role of e | fixed by e | still free | at most |
|---|---|---|---|
| a–y₁ | a, and g+t = a−y₁ | y, z | n² |
| a₂–y | y, and t = y−a₂ | a, z | n² |
| a₁–y₂ | z, and a+y = a₁+y₂ | a, t | 2n² |
| a₁–y₁ | t, and a+y−z = 2a₁ | a, y | n² |
| a₂–y₂ | y−t = a₂, and a+y+z = 2y₂ | a, y | n² |

Together 6n². With s(e)² ≤ Pn·w(e)s(e)²:

> Σ_{g∈𝒢} s(g)² ≤ (2P/n)·5·6n²·Σ_e s(e)² ≤ 60P²n²𝓠.

*Step 2: f is nearly constant on each class K.* Two elements v, v′ ∈ K have at least n²/(2P) pairs in common with which both form a triple of 𝒢, g and g′ (list of two; if v, v′ are leaves at one number, list of one). f_v−f_v′ = s(g)−s(g′), so (f_v−f_v′)² ≤ (2P/n²)·Σ 2(s(g)²+s(g′)²), summed over these pairs. Sum over all ordered pairs v, v′: each g is counted at most 2|K| times. So with c_K the mean of f on K,

> Σ_{v∈K}(f_v−c_K)² = (1/(2|K|))·Σ_{v,v′∈K}(f_v−f_v′)² ≤ (4P/n²)·60P²n²𝓠 = 240P³𝓠.

*Step 3: the six constants.* Write c_A, c_Y, c_D for the means on the even classes and o_A, o_Y, o_D for the odd ones. Take one of the four parity patterns with even sum. The class of Y has at least n/(2P) values in V′, and each is in at least n²/(2P) triples of 𝒢 with this pattern: at least n³/(4P²) triples. Each element is in at most n² of them. For each, (sum of the three constants)² ≤ 4(s(g)²+the three squares (f−c)²). On average:

> ρ² ≤ (4P²/n³)·4·(60P²n²𝓠+3n²·240P³𝓠) ≤ 12480·P⁵𝓠/n,

where ρ is the largest of |r₀|, …, |r₃|, with

> r₀ = c_A+c_Y+c_D, r₁ = c_A+o_Y+o_D, r₂ = o_A+c_Y+o_D, r₃ = o_A+o_Y+c_D.

Now r₁+r₂+r₃ = r₀+2(o_A+o_Y+o_D), so |o_A+o_Y+o_D| ≤ 2ρ. As o_A−c_A = (o_A+o_Y+o_D)−r₁, we get |o_A−c_A| ≤ 3ρ, and the same for Y and D. Let k be the trivial function with constants c_A, c_Y, −c_A−c_Y. Since |c_D+c_A+c_Y| ≤ ρ, all six constants are within 4ρ of k. Hence

> ‖f−k‖₂² ≤ 2·6·240P³𝓠+2·3n·16ρ² ≤ 1.3·10⁶·P⁵𝓠. ∎

*Proof of Lemma 1.* Let β(v) = 1−Σ_{e∋v, e∈H′} w(e). By (S1) and (B1), |β(v)| ≤ P^(−10)+2190h·2P·P/n ≤ 2P^(−10), since 12c < κ. Let (Lf)(v) = Σ_{e∋v} w(e)s(e), sum over H′. L is symmetric and ⟨f, Lf⟩ = 𝓠(f). So Lf = 0 exactly for trivial f (Lemma 2). The parts of V′ have the same size, and Σw is counted once in each part; so β has the same sum on each part and is orthogonal to all trivial functions. So there is f, orthogonal to the trivial functions, with Lf = β. Then ‖f‖ ≤ ‖f−k‖ for every trivial k, and ‖f‖² ≤ CP⁵⟨f, β⟩ gives, with b = max|β|,

> ‖f‖₂ ≤ CP⁵‖β‖₂ ≤ CP⁵(3n)^½·b.

*From the mean to the maximum.* f_v·(1−β(v)) = β(v)−Σ_{e∋v} w(e)·(the two other values of f). An element x is in at most 2P triples with v, so the last sum is at most (2P²/n)·Σ_x|f_x| ≤ (2P²/n)(3n)^½‖f‖₂ ≤ 6CP⁷b. So |f_v| ≤ 2(1+6CP⁷)b = O(P^(−3)), which is at most 1/6 for n large. Put x(e) = w(e)(1+s(e)). Then |s(e)| ≤ ½ and Σ_{e∋v} x(e) = 1−β(v)+(Lf)(v) = 1. ∎

## 5. The matching, and what it leaves over

**Thinning.** Keep each e ∈ H′ independently with probability p(e) = x(e)·n/(4P). As x ≤ 3P/(2n), this is at most 3/8; and p(e) ≥ 1/(8P²). Every degree has mean exactly n/(4P). For odd u ≠ u′ in V′ let 𝒯(u, u′) be the triples of (F-c); they lie in H′, and at least h²/(64P³) of them are kept in the mean. By Chernoff, with probability 1−o(1) all degrees in the kept system are (1 ± n^(−1/3))·n/(4P), and for all u, u′ at least h²/(128P³) triples of 𝒯(u, u′) are kept. **Fix one outcome H″ with these properties**, and Δ = (1+n^(−1/3))·n/(4P).

**The matching.** Apply Theorem EGJ to H″ with the weight functions ω₀ = 1 and ω_{u,u′} = 1 on 𝒯(u, u′), 0 elsewhere. The hypotheses: two elements are together in at most 2P ≤ Δ^½ triples; there are at most n² triples (a and y fix l) and 9n²+1 functions, fewer than exp(Δ^(ε²)); ω_{u,u′}(H″) ≥ n^(2−2κ−4c) ≥ Δ^(3/2); and |H″| ≥ |A′|·n/(5P) ≥ n²/(5P²) ≥ Δ^(3/2), as |A′| ≥ 2n/P−730h ≥ n/P. We get a matching M in H″ with

* at least (1−Δ^(−1/900))(1−2n^(−1/3))·|A′| triples. (1−c)/900 > 0.0011, so in each part at most **n^0.999** elements are left over. Let U be the set of all of them, |U| ≤ 3n^0.999;
* for all odd u ≠ u′ at least h²/(40P²n) ≥ n^(1−2κ−3c) = n^0.999497 triples of 𝒯(u, u′) in M.

**The number of odd elements in U is even.** The sum of all elements is even, and so is the sum of each triple. In the reserve, F, the sets Y* and the pairs are even elements, and the private elements of a switch are two triples ("without"). So ΣU is even.

**Odd left-overs.** Pair them up. For a pair u, u′ take a triple {p, q, e} ∈ M from 𝒯(u, u′), with links f, f′ ∈ F¹. Break it: use {u, p, f} and {u′, q, f′} instead, and cover the even element e by {e, f₁, f₂} with f₁, f₂ ∈ F¹ (F-a). (p, q, e are covered by M, so they are not in U.)
**Even left-overs.** Cover each by two elements of F¹ (F-a).

Do this one after the other with elements of F¹ and triples of M not used before. In all at most 2|U| ≤ 6n^0.999 elements of F¹ and 1.5n^0.999 triples of M are used. A used element of F¹ is the first link of at most 2 triples of M in 𝒯(u, u′) (u and f leave 2 values p, and p is in at most one triple of M), and the second link of at most 2; a used triple spoils itself; and a used element of F¹ is in at most 2 pairs of (F-a) for a given v. So at most 26n^0.999 choices are spoiled at any time. There are at least n^0.999497 choices for the triple and h²/(2nP) ≥ ½n^0.999499 for the pair. So this always goes through.

**Exactly h.** Now V′ is matched, together with some elements of F¹. The parts of V′ have the same size and every triple used has one element in each part. So the same number c₀ of elements of F¹ is used in each part, and c₀ ≤ 2n^0.999 < h. Use also h−c₀ triples of F². Then exactly h elements of F are gone in each part, and by §3 the rest of the reserve can be matched exactly. This proves Theorem 1. ∎

## 6. Random sets pass the tests: proof of Theorem 2

For n large n/3 ≤ g ≤ n, and n ≤ G(l) ≤ 2n for l ≤ H₀. So each candidate is present with probability at least τ/3 and at most 1. Let H be all triples present and w(a, y, l) = n²/(τ²g(a)g(y)G(l)). Then 1/(Pn) ≤ 2/n ≤ w ≤ 9/(τ²n) ≤ P/n. We show that (S1)–(S4) fail with probability o(1), whatever the sizes; Theorem 1 then gives the claim.

**(S1).** For a slot a the mean is Σ_y (τg(y)/n)(τG(l)/n)·w = Σ_{1≤|a−y|≤H₀} 1/g(a) = 1. The same for a number. For a length l: the sum over the G(l) ordered pairs at distance l of 1/G(l), so 1. One choice changes a sum by at most 2P/n. McDiarmid with at most 2n choices: a deviation of n^(−0.4) < P^(−10) has probability at most 2exp(−n^0.2/(4P²)).

**How the counts are bounded.** Each count below runs over one or two parameters, and a term asks that at most 82 given candidates are present. If some of these coincide, that only helps; so a term has probability at least (τ/3)^82 ≥ 3^(−82)·n^(−0.41c). The mean is a constant times this times n, or n², which is more than 2n/P, or 2n²/P. One choice changes the count by O(1), or O(n). McDiarmid: a deviation of n^0.6, or n^1.6, has probability at most exp(−n^0.1). There are n^(O(1)) counts. So it is enough to give enough parameters for which all candidates are in range: slots and numbers in [0, N], lengths in [1, H₀]. *Middle* means [3N/8, 5N/8].

**(S2).** v an even slot or number: the other number even and within H₀ of v; about N/4 at least. v an even length: a even in [0, N−v], y = a+v; about N/4 at least.

**(S3).** For x ∈ [0, N], the *near middle* of x is [3N/8, N/2] if x ≤ N/2 and [N/2, 5N/8] otherwise; its distance from x is at most N/2. p and q are odd.

| u, u′ | p | q | e | f | f′ |
|---|---|---|---|---|---|
| two slots | number, near middle of u | length ≤ N/8 | slot p+q | length \|u−p\| | number u′+q if u′ ≤ N/2, else u′−q |
| slot, number | number, near middle of u | slot, near middle of u′ | length \|p−q\| | length \|u−p\| | length \|u′−q\| |
| slot, length | number, near middle of u | slot, middle | length \|p−q\| | length \|u−p\| | number q+u′ if q ≤ N/2, else q−u′ |
| two lengths | slot, middle | number, middle | length \|p−q\| | number p+u if p ≤ N/2, else p−u | slot q+u′ if q ≤ N/2, else q−u′ |

Two numbers, and number with length: exchange slots and numbers. All e, f, f′ are even and in range (p+q ≤ 3N/4, |p−q| ≤ N/4). That a length is 0, or that two of e, f, f′ are equal, is one equation, so it costs O(n) pairs (p, q). There remain at least N²/256−O(n) pairs.

**(S4), the values t.** Let T be [1, N/8], except for a list of numbers with y < N/2, where T = [−N/8, −1]. The triples (a, y, z), with even sum and a₁ ≠ a, are taken from these ranges:

| list of | ranges | a₁ = (a+y−z)/2 | y₂ = (a+y+z)/2 | \|a−y\| | z |
|---|---|---|---|---|---|
| lengths | a, y middle | N/8 to 5N/8 | at most 7N/8 | ≤ N/4 | ≤ N/2 |
| slots | y middle, z ≤ N/8 | N/8 to 13N/16 | at most 7N/8 | ≤ 5N/8 | ≤ N/8 |
| numbers | a middle, z ≤ N/8 | N/8 to 13N/16 | at most 7N/8 | ≤ 5N/8 | ≤ N/8 |

For t ∈ T: |g| ≤ (z+|a−y|)/2 ≤ 3N/8, so |g+t| ≤ N/2, hence ≤ H₀. If t > 0, then y₁ = a₁−t ≥ 0 and a₂ = y−t ≥ 3N/8−N/8. If t < 0, then a₂ = y+|t| ≤ 5N/8 and y₁ = a₁+|t| ≤ (5N/8+N/2)/2+N/8 = 11N/16. Leave out t = −g. So for each such (a, y, z) the four candidates y₁, a₂, |t|, |g+t| are in range for at least N/8−2 values t. By the bound above, with probability 1−o(1) they are present for at least n/P values t, for all these (a, y, z) at once.

**(S4), the pairs.** Take any list of at most 40 whole numbers of one kind and parity. The pairs in the ranges above with the wanted parities number at least N²/128−O(n). Leave out those with a₁ = a or y₂ = y for some member of the list: one equation each, so O(n) pairs. A term asks that the two elements of the pair and a₁, y₂ for each member of the list are present: at most 82 candidates. One choice changes the count by at most 82n. So with probability 1−o(1), for all these lists (at most n^O(1)), at least n²/P pairs have all of these present. If the list consists of present elements, then with each v_i the edge a₁–y₂ (length z) is in H, and for the n/P values t above so are the four other edges. So each {pair, v_i} is switchable. ∎

## 7. Remarks

* **Long lengths must be gone before this finish starts.** By (S1) and w ≤ P/n, a free length l is in at least n/(2P) triples; it is in at most 2(n−l)P. So n−l ≥ n/(4P²) for every free length.
* **What each condition is used for.** (S1): only through max|β|. (S2): even left-overs and F². (S3): odd left-overs. (S4): lists of up to 40 only for even elements (the pattern); lists of one and two for all parities (Lemma 2).
* **How many leaves.** (S0) forces m ≥ 2n^(1−c). In Theorem 2, m is of order τn at least, so about n^(1−c/200) at the lower end.
* **"n large" is not made explicit**, and it is astronomically large with these constants.

## 8. By hand, by machine, by others

**No step rests on a computation**, so nothing in the proof remains machine-only. It rests on two published theorems. I compared both statements with the print (EGJ, Theorem 1.2; Montgomery, Lemma 2.8, and Kwan's form of it); I did not check their proofs.

**Own check** ([`check.py`](check_switches_B/check.py), written from the definitions, half a minute; the samples vary a little from run to run). None of it tests "n large".

1. The switch: 49,625 cases.
2. The role counts of Lemma 2, step 1, with up to 3 leaves at a number, n ≤ 26: at most about 0.4n² against the n² and 2n² allowed.
3. (F-c): in random and in packed small examples at most 12.0h² triples (so 12 is right) and at most 8.0h through one element (16h allowed).
4. Lemma 1, up to 2 leaves at a number, m about 100 and 200, 8 and 16 elements deleted in each part: sums off by up to about 0.25 before, 10^(−15) after. The third eigenvalue is about 0.4 in both.
5. Theorem 2: the sums of (S1) exact in fractions for N = 16 to 40; all ranges of (S4) for N = 40, 47, 64, 81; (S3) for sampled pairs at N = 300 and 401, at least about N²/400 pairs (p, q).
6. **The whole finish from §3 and §5**, 18 runs on random sets, m about 2,400: reserve with three pieces, two odd and four even left-overs, breaking, "exactly h", and the switches. Every slot, number and length is used once in every run, for each of the six combinations of kinds of the odd pair. Here h = 5, the pattern is a small one (all 252 removals checked), a greedy matching stands for Theorem EGJ (what it misses is struck from the sets), and the links of the left-overs are put into F¹ by hand, since at this size a random F¹ would not contain them.
