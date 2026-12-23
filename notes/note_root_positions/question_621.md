# Balance, parity and Question 6.2.1: the proofs

Supplement to [note.md](note.md), which has the definitions, the references and the status words. Both proofs are **Argued**: written and checked by one writer. The statement of Proposition 7 also has a longer proof, by cases, in [slots_B.md](../../tools/meet/referee/slots_B.md) Part 3 (a), read by [three_C.md](../../tools/meet/referee/three_C.md).

**Proposition 7.** *Let T have maximum degree at most 3. Then the classes can be given positions with Σ(deg−1)x = 0 if and only if T does not have the parity property.*

*Proof.* An *arrangement* gives each class its positions, with no condition on edges. Put V = Σ(deg−1)x = Σ deg·p − (n−1)(n−2)/2, an integer. Exchanging the vertices at two neighbouring positions of a class changes V by the difference of their degrees, so by 0, ±1 or ±2. Reversing both classes changes V to −V, and can be done by such exchanges.

*Each class has degrees of one parity only.* Then V has the same parity for all arrangements. If V is even, start where V ≥ 0 and go to the reversed arrangement: V moves through even numbers by steps of at most 2, so it takes the value 0. If V is odd it is never 0. It remains to see when V is odd. The classes cannot both be even, since there are leaves. If both are odd, then a and b are odd, because the degree sums n−1 = a+b−1 are congruent to a and to b modulo 2. There V ≡ a(a−1)/2 + b(b−1)/2 − (n−1)(n−2)/2 = −(a−1)(b−1), which is even. If one is odd and one even, V is odd exactly under the parity property, by the computation in §3 of the note.

*Some class M has a vertex of degree 2 and one of odd degree.* The parity property fails, and we must reach V = 0. Again go from V ≥ 0 to −V. If 0 is not met, some exchange takes V = 1 to V = −1. It replaces degrees (1, 3) at positions i, i+1 of some class by (3, 1). Call the arrangements before and after it σ and σ′.

(∗) *If in σ some two neighbouring positions of M, both different from the exchanged ones, hold a vertex of degree 2 and one of odd degree, then 0 is reached.* These two positions are the same in σ′. If the degree goes up by 1 from the lower to the higher position, exchange them in σ: V goes from 1 to 0. If it goes down by 1, exchange them in σ′: V goes from −1 to 0.

If (∗) does not apply, the exchanged pair is in M, the positions of M below i hold only degree 2 or only odd degrees, and so do the positions above i+1. They are not all odd. Suppose there are vertices of odd degree on one side and of degree 2 on the other. Move the nearest vertex of degree 2 across the pair (1, 3). The two exchanges change V by +1 and then −1, so V = 1 again, and the pair (1, 3) can still be exchanged. Now this vertex stands next to a vertex of odd degree outside the pair, and (∗) applies. Otherwise M has one vertex of degree 1, one of degree 3 and at least one of degree 2, and no others.

In this last case let M have size a ≥ 3. Its degree sum is 2a = a+b−1, so b = a+1. The other class does not have all degrees equal, since a+1 divides 2a only for a = 1. In σ, M contributes x(3) − x(1) = 1, writing x(j) for the vertex of degree j, so the other class contributes 0. Exchange two neighbours of different degree in that class: it now contributes e ∈ {±1, ±2}. As a ≥ 3, the vertices of degree 1 and 3 can be placed in M with x(3) − x(1) = −e. The remaining vertices of M have degree 2, so M contributes −e. ∎

**Corollary 8.** *If the Conjecture holds from N on, then for every tree with n ≥ max(N, 8) vertices and maximum degree at most 3: T has no α-labelling exactly when it has the parity property.*

*Proof.* One direction is the theorem of [BCMRS]. For the other let T not have the parity property and take the arrangement of Proposition 7. If some vertex v has degree 2, then p(v) ∈ B(v) = D(v), so T has an α-labelling. Otherwise all degrees are 1 or 3 and there are n/2 + 1 > 4 leaves. At most four vertices are at end positions, so some leaf v is not. Its position is in B(v) and is no exception, so it is in D(v). ∎
