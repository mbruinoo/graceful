# The finish with plain leaves, by switches prepared beforehand

[Brief](../../notes/briefs/2026-12-31_prepared_switches.md) · settles Statement F of [`NO_STARS.md` §5](NO_STARS.md) · 31 Dec 2026

## 0. What was found

1. **The finish with plain leaves works (Theorem 1; proof complete, unrefereed).** Place all of a tree except m leaves. If the numbers and lengths that are still
   free, and the places where the leaves wait, are evenly spread, and one parity condition holds, then the leaves can be placed so that every number and every length is
   used exactly once. No cherries and no big stars are needed. m may be n^(1−c) or any larger amount.
2. **"Evenly spread" is five kinds of counts** (§2), each a sum of the kind the [two-star proof](../../notes/proofs/two_stars_B_31dec.md) follows. Random sets
   pass them (Theorem 2; proof complete, unrefereed).
3. **What it leaves open.** For "almost every tree is graceful" two gaps remain, the second and third of [`NO_STARS.md` §6](NO_STARS.md): a law on whole numbers
   with these properties, and the random placing that produces it. **Not proved: any new theorem on whole trees.**

![one switch in a tree of 17 nodes, both ways](../../figures/switches.png)

*One switch. Left: a graceful labelling; three leaves are coloured. Right: the red leaf has been taken away, and the blue and orange leaf have changed numbers. Number 7 and length 6 are
now free, and everything else is still used once. So a prepared pair of leaves (blue, orange) can take in one more leaf, one more number and one more length, or not, as needed.* ([Script](../figs/switches.py); it re-checks both labellings.)

**Method and credit.** Setting aside a small flexible part that can absorb what a random matching leaves over: the absorption method, with the sparse pattern of
Montgomery (Lemma M below) as used by [Kwan](https://arxiv.org/abs/1611.02246) for matchings in random triple systems. The random matching itself: [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946), Theorem 1.2.
What is worked out here is the switch for differences on an interval, its even/odd bookkeeping, and the exact correction of the weights (Lemma 2).

## 0.1 Words

| handle | plain meaning | example (picture) |
|---|---|---|
| slot a | a waiting leaf whose neighbour has number a | red leaf: slot 3 |
| element | a slot, a free number or a free length | |
| part | all slots (A), all free numbers (Y), or all free lengths (D) | |
| triple {a, y, l} | slot a may take number y, with length l = \|a−y\| | {3, 1, 2} |
| even, odd element | by its number a, y or l. In every triple a+y+l is even | |
| switch | six private elements that can be used up with or without three given ones | private: slots 2, 6, numbers 1, 8, lengths 1, 2; given: slot 3, number 7, length 6 |
| flexible set F | even elements of which any h in each part may be taken away | |
| reserve | F and all switches | |

## 1. The switch

Let a, y, z be a slot, a number and a length with a+y+z even, and let t ≠ 0 be an integer. Put

> a₁ = (a+y−z)/2, y₂ = (a+y+z)/2, y₁ = a₁−t, a₂ = y−t, g = (z−y+a)/2.

| | edges | lengths |
|---|---|---|
| without a, y, z | a₁–y₁, a₂–y₂ | \|t\|, \|g+t\| |
| with a, y, z | a–y₁, a₂–y, a₁–y₂ | \|g+t\|, \|t\|, z |

*Check.* a₂−y₂ = y−t−(a+y+z)/2 = −(g+t). a−y₁ = a−a₁+t = g+t. y₂−a₁ = z. ∎ So the private elements a₁, a₂, y₁, y₂, |t|, |g+t| are used up either way.

Given a, y, z the elements a₁ and y₂ are forced; only t is free. So a given triple may have no switch at all. This is why the pattern below asks for
*good* pairs instead of switches for arbitrary triples.

**Switchable.** Fix sets A, Y, D and a system H of allowed triples (§2). {a, y, z} is *switchable* if a+y+z is even, a₁ ≠ a, y₂ ≠ y, and for at least n/P values t all five edges of the table are in H.

## 2. The theorem

n is large, numbers lie in [0, n−1], **c = 10^(−6), P = n^c**. Given are

* m waiting leaves, at most P of them at any one number (A: the slots; each leaf is its own slot);
* a set Y of m free numbers, a set D of m free lengths;
* a weight w(a, y, l) ≥ 0 on triples l = |a−y|, a ∈ A, y ∈ Y, l ∈ D, that depends only on the three numbers. H is the set of triples with w > 0, and there 1/(Pn) ≤ w ≤ P/n.

Numbers of ways are counted in *values*: two leaves at the same number count once, and one of them is fixed as the representative.

* **(S0)** Each part has at least n/P even and at least n/P odd values.
* **(S1) regular:** for every element v: Σ_{e ∋ v} w(e) = 1 ± P^(−10).
* **(S2)** Every even element lies in at least n/P triples of H with three even elements.
* **(S3) breaking:** for any two odd elements u ≠ u′ there are at least n²/P triples {p, q, e} ∈ H with p, q odd and e even, and even elements f, f′, such that {u, p, f} ∈ H, {u′, q, f′} ∈ H, and e, f, f′ are different.
* **(S4) pairs for a list:** let v₁, …, v_k (k ≤ 40) be elements of one part with different values, all of the same parity; and choose a parity for each of the two other parts so that the sum with the v_i is even. Then there are at least n²/P pairs in the two other parts, of these parities, that form a switchable triple with *each* v_i.

**Theorem 1.** *For n large: if (S0)–(S4) hold and ΣA + ΣY + ΣD is even, then the leaves can be matched to Y so that the lengths |a−y| are exactly D.*

(The parity condition is necessary, since every triple has even sum.) (S1) is needed with weights; §6 gives an explicit case.

**Three simple bounds, used throughout.** (B1) Two elements lie together in at most 2P triples, and in at most 2 if only representatives are counted. (B2) An element lies in at most 2n triples.
(B3) One given element is a, y, z, a₁ or y₂ for at most 2n pairs of (S4) for each v_i. (For example a₁ = (a+y−v_i)/2 fixes a+y.) For a given triple {a, y, z}, one given element is among a₂, y₁, |t|, |g+t| for at most 6 values t.

**Two quoted results.**

**Theorem EGJ** ([Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946), Theorem 1.2). *Let δ ∈ (0,1), r ≥ 2, ε = δ/(50r²), Δ large. Let 𝓗 be r-uniform with maximum degree ≤ Δ, any two vertices together in at most Δ^(1−δ) edges, at most exp(Δ^(ε²)) edges, and 𝓦 a set of at most exp(Δ^(ε²)) weight functions on the edges. Then there is a matching M with ω(M) = (1 ± Δ^(−ε)) ω(E)/Δ for all ω ∈ 𝓦 with ω(E) ≥ Δ^(1+δ)·max ω.* Used with r = 3, δ = ½, ε = 1/900.

**Lemma M** (Montgomery; quoted from [Kwan](https://arxiv.org/abs/1611.02246), Lemma 5.3). *For large h there is a bipartite graph with sides X and Y* ⊔ *Z, |X| = 3h, |Y| = |Z| = 2h, maximum degree 40, such that after removing any h vertices from Z there is a perfect matching.*

**Plan.** Put **κ = 1/4000, h = ⌈n^(1−κ)⌉**. (1) Set aside F and switches (§3). (2) Correct the weights so that what is left is *exactly* regular (§4). (3) A random matching leaves at most
n^(1−1/1000) elements over; F takes them in (§5). (4) The switches use up the rest of F. The order of sizes is n^(1−1/1000) ≪ n^(1−2κ) ≪ h, with powers of P to spare: 2κ + 40c < 1/1000.

## 3. The reserve

**F¹.** In each part take each even value (representative) with probability (h+n^(0.6))/(number of even values in the part), independently, and throw away some so that exactly h are left. By (S0) this makes sense, and every even value is taken with probability at least h/n. With probability 1−o(1) at most 2n^(0.6)+1 are thrown away in each part, and:

* **(F-a)** every even v has at least h²/(2nP) pairs f, f′ ∈ F¹ with {v, f, f′} ∈ H. *The mean before throwing away is at least (n/P)(h/n)², by (S2); one element of F¹ changes the count by at most 2 (B1). McDiarmid: deviation at most n^(0.6). Throwing away costs O(n^(0.6)). And h²/n ≥ n^(1−2κ).*
* **(F-b)** for all odd u ≠ u′ there are at least h²/(4P) triples {p, q, e} as in (S3) with f, f′ ∈ F¹ and e ∉ F¹. *The mean is at least (n²/P)(h/n)²(1−o(1)); one element changes the count by at most 20n; deviation at most n^(1.6); throwing away costs O(n^(1.6)).*

**F².** h disjoint triples of H with three even elements, chosen one after the other, each uniformly from all those (representatives) disjoint from everything chosen before. By (S0) and (S2) there are at least n²/(3P²) of them, and an element spoils at most 2n. **F = F¹ ∪ F²** has 2h elements in each part.

**The pattern.** We describe the piece for D; there is one for A and one for Y in the same way. Let R be the graph of Lemma M, with Z = F ∩ D and with Y* = 2h further even lengths, chosen at random from those not used. For each x ∈ X choose a pair (a_x, y_x) of an even slot and an even number that forms a switchable triple with every length z that is a neighbour of x in R. There are at most 40, so (S4) applies. For each edge xz of R choose a value t and with it a switch for {a_x, y_x, z}. All choices are made one after the other, uniformly at random from the choices whose new elements (for x: a_x, y_x and all a₁, y₂ for its neighbours z; for xz: a₂, y₁, |t|, |g+t|) are different from each other and from everything chosen before.

*There are enough choices.* The reserve has at most 2200h elements in each part (each piece: 2h+2h in one part, 3h pairs, at most 120h switches). By (B3) they spoil O(hn) pairs, against n²/P, and O(h) values t, against n/P; h·P² ≪ n. Coincidences among the new elements: a₁ for different z are different, and so are y₂; a₁ = a and y₂ = y are excluded by definition; in the pieces for A and Y each coincidence is one equation, so O(n) pairs; for t, note g ≠ 0 (g = 0 means z = y−a, a₁ = a), so each coincidence is O(1) values t. ∎

**What the pattern does.** *If any h elements of F are taken away in each part, the rest of the reserve can be matched exactly.* For the piece of D: after removing h elements from Z, R has a perfect matching. For each matched edge xz use the switch *with* a_x, y_x, z; for all other edges of R use the switch *without*. Every private element is used once. Same for A and Y. ∎

The reserve has the same number of elements in each part: each piece has 4h in one part and 3h in each of the other two, and switches are balanced.

**(F-c)** *With probability 1−o(1), for all odd u ≠ u′ at least h²/(8P) of the triples in (F-b) avoid the whole reserve.*
*Proof.* Fix u, u′ and F¹ and look at the choices made after F¹, at most 2200h·3 of them. Each adds at most 82 elements, and is uniform among at least n/(4P), or n²/(4P²), choices; so by (B1)–(B3) each given element is added with probability at most P³/n, whatever happened before. The triples {p, q, e} with links f, f′ ∈ F¹ number at most 8h² (f fixes p up to 2 values, f′ fixes q, then e). So the mean loss in one choice is at most 8h²·3·P³/n, in total O(h³P³/n) ≪ h²/P, since κ > 5c. The loss in one choice is at most B = 82·8h: given p there are at most 2h values q, then 2 values e, and similarly for the others. For variables 0 ≤ X_j ≤ B with conditional means μ_j, E exp(ΣX_j/B − 1.72Σμ_j/B) ≤ 1. Hence P(ΣX_j > 2Σμ_j + λ) ≤ exp(−λ/B). Take λ = h²/(16P): exponent at least h/(20000P). There are at most 9n² pairs u, u′. ∎

Fix a reserve with (F-a), (F-c). Call it Q, and let V′ = (A ∪ Y ∪ D) ∖ Q, H′ the triples of H inside V′. The parts of V′ have equal size.

## 4. Correcting the weights exactly

Removing Q spoils (S1) by up to |Q|·2P·P/n. The matching would then leave about |Q| elements over, *more than F can take in*. (This is the step at which a direct attempt stops.) The remedy:

**Lemma 1 (exact weights).** *There are weights x(e), ½w ≤ x ≤ 2w on H′ with Σ_{e∋v} x(e) = 1 for every v ∈ V′.*

For a function f on V′ put s(e) = f_a+f_y+f_l for e = {a, y, l}, and Q(f) = Σ_{e∈H′} w(e)s(e)². Call f *trivial* if it is constant on each part and the three constants have sum 0. Then Q(f) = 0.

**Lemma 2 (gap).** *There is an absolute constant C with ‖f − k‖₂² ≤ C·P⁶·Q(f) for some trivial k.*

*Proof.* (S0) and (S4) for lists of one or two elements hold in V′ with 2P in place of P: a pair is lost if it, a₁ or y₂ meets Q, which happens for O(|Q|n) pairs; and of the values t for any triple O(|Q|) are lost. (If a representative is lost, its value counts as lost. In a switchable triple the slot a may be any leaf with that number.)

*Step 1: from edges to switchable triples.* For g = {a, y, z} put s(g) = f_a+f_y+f_z. By the table in §1, s(g) = (sum of s over the three edges "with") − (sum over the two "without"). So s(g)² ≤ 5·(sum of the five s(e)²), for each of at least n/(2P) values t. A given edge in a given role leaves at most 2n² possibilities for (g, t): of the four free parameters a, y, z, t it fixes two. Hence

> Σ_g s(g)² ≤ (2P/n)·5·10n²·Σ_e s(e)² ≤ 100Pn·Pn·Q(f) = 100P²n²Q(f).

*Step 2: f is nearly constant on elements of the same part and parity (a class).* Two such v, v′ have at least n²/(2P) pairs in common, and f_v−f_v′ = s(g)−s(g′) for the two triples. So (f_v−f_v′)² ≤ (4P/n²)Σ(s(g)²+s(g′)²), and summing over v, v′: at most (4P/n²)·2n·100P²n²Q = 800P³nQ. A class has at least n/(2P) elements. With c_K the mean on class K: Σ_{v∈K}(f_v−c_K)² ≤ 1600P⁴Q.

*Step 3: the six constants.* Write c_A, c_Y, c_D for the even classes, o_A, o_Y, o_D for the odd ones. For each of the four parity patterns with even sum there are at least n³/(4P²) switchable triples, and each element is in at most n² of them. Averaging (sum of constants)² ≤ 4(s(g)² + three squares (f−c)²) gives at most O(P⁶Q/n) for the square of each of

> c_A+c_Y+c_D, c_A+o_Y+o_D, o_A+c_Y+o_D, o_A+o_Y+c_D.

If all four are 0, add the last three: (c_A+c_Y+c_D) + 2(o_A+o_Y+o_D) = 0, so o_A+o_Y+o_D = 0, and o_A = −(o_Y+o_D) = c_A, and likewise o_Y = c_Y, o_D = c_D: f is trivial. By linear algebra in six dimensions the constants are always within O((P⁶Q/n)^½) of trivial ones. Together: ‖f−k‖₂² ≤ O(P⁴Q) + 3n·O(P⁶Q/n). ∎

*Proof of Lemma 1.* Let β(v) = 1 − Σ_{e∋v, e∈H′} w(e). By (S1) and (B1), |β| ≤ P^(−10) + 6600h·2P·P/n ≤ 2P^(−10). Let (Lf)(v) = Σ_{e∋v} w(e)s(e), a symmetric operator with ⟨f, Lf⟩ = Q(f). By Lemma 2 its kernel is the set of trivial functions. The three parts have the same size, and Σw is counted once in each part, so β has the same sum on each part: it is orthogonal to the kernel. So there is f orthogonal to the kernel with Lf = β, and ‖f‖₂² ≤ CP⁶⟨f, β⟩, so ‖f‖₂ ≤ CP⁶‖β‖₂ ≤ CP⁶(3n)^½ max|β|.
*From the mean to the maximum.* f_v·Σ_{e∋v}w(e) = β(v) − Σ_{e∋v} w(e)·(the two other values of f). The factor on the left is at least ½. An element x is in at most 2P triples with v, so the last sum is at most (P/n)·2P·Σ_x|f_x| ≤ (2P²/n)(3n)^½‖f‖₂ ≤ O(P⁸) max|β|. So max|f| ≤ O(P⁸)·2P^(−10), which is at most 1/6 for large n. Put x(e) = w(e)(1+s(e)). Then Σ_{e∋v}x(e) = 1−β(v)+β(v) = 1. ∎

*Seen by program* ([`switches_check.py`](switches_check.py), [output](switches_check.out)): for random sets of density 0.4 to 1, n up to 800, L (scaled to diagonal 1) has exactly two eigenvalues 0 and the next one is between 0.44 and 0.51. So the gap is really a constant there; the powers of P are only what the short argument gives.

## 5. The matching, and what it leaves over

**Thinning.** Keep each e ∈ H′ independently with probability p(e) = x(e)·n/(4P). As x ≤ 2P/n this is at most ½; and p(e) ≥ 1/(8P²). By Chernoff, with probability 1−o(1) every degree in the kept system H″ is (1 ± n^(−1/3))·n/(4P). Put Δ = (1+n^(−1/3))n/(4P).

**Weight functions.** ω₀ = 1; and for odd u ≠ u′ in V′, ω_{u,u′}(e) = 1 if e is one of the triples counted in (F-c), otherwise 0. By (F-c) and Chernoff, ω_{u,u′}(H″) ≥ h²/(8P)·1/(16P²) for all u, u′. This is larger than Δ^(3/2), since 2κ+3c < ½. Two elements are in at most 2P ≤ Δ^(1/2) triples. There are at most n³ triples and 9n²+1 functions, fewer than exp(Δ^(ε²)) for large n. By Theorem EGJ there is a matching M in H″ with

* at least (1−Δ^(−1/900))(1−3n^(−1/3))|A′| triples. So in each part at most **n^(1−1/1000)** elements are left over. Call the set of all of them U;
* for all odd u ≠ u′ at least h²/(300·P²·n) ≥ n^(1−2κ−3c) triples of M counted in (F-c).

**The number of odd elements in U is even.** The sum of all elements is even. So is the sum of each triple of M. In the reserve, F, the lists Y* and the pairs are even elements, and the private elements of a switch are two triples ("without"). So ΣU is even.

**Odd left-overs.** Pair them up. For a pair u, u′ take a triple {p, q, e} ∈ M counted for u, u′, with links f, f′ ∈ F¹. Break it: use {u, p, f} and {u′, q, f′}, and cover e, which is even, by {e, f₁, f₂} with f₁, f₂ ∈ F¹ (F-a).
**Even left-overs.** Cover each by two elements of F¹ (F-a).
Do this one after the other with unused elements. In all at most 20·n^(1−1/1000) elements of F¹ and triples of M are used. Each used one spoils at most 4 of the choices for a given pair, or a given element (B1; an element is in at most one triple of M). There are at least n^(1−2κ−3c) choices each time. So this always goes through.

**Exactly h.** Now everything outside the reserve is matched, together with some elements of F¹. All parts had equal size, and each triple takes one element from each part; so the same number c₀ ≤ 20n^(1−1/1000) < h of elements of F¹ is used in each part. Take also h−c₀ triples of F². Exactly h elements of F are gone in each part. By §3 the rest of the reserve can be matched exactly. This proves Theorem 1. ∎

## 6. Random sets pass the tests

Let N = n−1, H₀ = ⌊N/2⌋. Let g(x) be the number of y ≠ x in [0, N] with |x−y| ≤ H₀, and G(l) = 2(n−l). Then n/3 ≤ g ≤ n, n ≤ G ≤ 2n. Take n^(−c/200) ≤ τ ≤ ½ and choose, all independently, x ∈ A with probability τg(x)/n (one leaf each), x ∈ Y with probability τg(x)/n, and l ∈ D, 1 ≤ l ≤ H₀, with probability τG(l)/n.

**Theorem 2.** *With probability 1−o(1) these sets have the property: if |A| = |Y| = |D| and ΣA+ΣY+ΣD is even, the leaves at A can be matched to Y with lengths exactly D.*

*Proof.* Take w = n²/(τ²·g(a)g(y)G(l)). Then 1/(2n) ≤ w ≤ P/n. We check (S0)–(S4); the probability that one fails is o(1), whatever the sizes.
**(S1).** For a slot a the mean is Σ_y (τg(y)/n)(τG/n)·w = Σ_{1≤|a−y|≤H₀} 1/g(a) = 1. Same for y. For a length l: Σ over ordered pairs at distance l of 1/G(l) = 1. One element changes a sum by at most 2P/n; McDiarmid: deviation at most n^(−0.4).
**The counts.** Each is a number of terms with one or two free parameters. A term asks that a bounded number of elements (at most 90) are present. Apart from O(1), or O(n), terms these are different, so a term has probability at least (τ/3)^90 ≥ n^(−c/2)·3^(−90). One element changes a count by O(1), or O(n). By McDiarmid the count is within n^(0.6), or n^(1.6), of its mean, with probability 1−exp(−n^(0.1)), and there are only n^(O(1)) counts. So it is enough to show a constant share of the parameters for which all elements are in range. "Middle" means [3N/8, 5N/8].

* *(S0), (S2):* clear for S0. S2, slot or number v: the other number within N/2 of it. Length l: a in [0, N−l], y = a+l.
* *(S3).* u, u′ slots: p a middle number on u's side with |u−p| ≤ H₀; q ≤ N/8 a length; e = p+q; f = |u−p|; f′ = u′±q with the sign towards the middle. The same with slots and numbers exchanged. u slot, u′ number: p a number, q a slot, both within H₀ of u and u′ and of each other (e = |p−q|): the middle and the right side of it. u slot (or number) and u′ length: p a middle number (slot) as before, q a middle slot (number), f′ = q±u′, which is in range for one sign, e = |p−q|. Both lengths: p a middle slot, q a middle number, f = p±u, f′ = q±u′, e = |p−q|.
* *(S4), the elements a₁, y₂.* List of lengths z: a, y middle; then a₁ ≥ 3N/8−N/4 and y₂ ≤ 5N/8+N/4. List of slots a: y middle, z ≤ N/8; then N/8 ≤ a₁ and y₂ ≤ (N+5N/8+N/8)/2. List of numbers y: a middle, z ≤ N/8, the same.
* *(S4), the values t:* |t| ≤ N/8, and t > 0, except for a list of numbers with y < N/2, where t < 0. Then y₁ = a₁−t and a₂ = y−t are in range. In the first case |g| ≤ (z+|a−y|)/2 ≤ (N/2+N/4)/2 = 3N/8, in the others |g| ≤ (N/8+5N/8)/2 = 3N/8; so |g+t| ≤ N/2. The four elements y₁, a₂, |t|, |g+t| are present for at least n/P values t, at the same time for all a, y, z in these ranges. That gives switchable: all five edges are then in H. ∎

(The conditions on a₁ and y₂ for a list of lengths depend on a+y only. So the count is n times a count with one parameter; that is still at least n²/P, and one element changes it by O(n).)

## 7. What this changes in the plan, and what it does not

* **Statement F is Theorem 1.** "Evenly spread" is (S0)–(S4). The parity condition is (★) of the base proof and is arranged there in the last piece.
* **Cherries were not needed.** They would give one more free parameter, but the switches above already have enough. So the condition is only on leaves.
* **What the placing must deliver** (for gaps 2 and 3): a law for the numbers of the waiting leaves' neighbours, of the free numbers and of the free lengths, with a weight w between 1/(Pn) and P/n that makes (S1) exact up to P^(−10); and the counts (S2)–(S4). (S1) is a test with two factors ι and can be among the core tests. (S2)–(S4) only need lower bounds, so they can be follower tests; they have up to about 90 factors in place of 6, which makes the constant K₂ there larger and c smaller, nothing else that I can see. *Not carried out.*
* **A warning for gap 2.** The law of [`NO_STARS.md` §3](NO_STARS.md) thins out near the ends. Where it falls below n^(−c) the weight bounds fail. So it has to stay above a small power, or the thin zone has to be treated by itself.
* **The numbers.** c = 10^(−6) is chosen for easy reading. "Large n" is astronomically large, as always with this method.

**Dead ends on the way.** (i) *Switches for an arbitrary left-over {a, y, z}:* a₁ and y₂ are forced, so most triples have none. (ii) *A reserve of ready triples with odd elements* to repair parity: not needed, the main matching itself has enough breakable triples, thanks to the weight functions in Theorem EGJ. (iii) *No correction of weights:* the left-over is then as large as the reserve (§4).

**For the referee.** The places where an error would be fatal: (F-c), with powers h³/n against h²; Lemma 2, Step 1 (counting roles) and Step 3; "exactly h" in §5. EGJ was read in the arXiv HTML version (statement only, not its proof); Lemma M is quoted from Kwan, not from Montgomery's paper. The program checks the identity of §1, complete lists of up to 10 lengths, the ranges of §6 and the gap; no step rests on it.
