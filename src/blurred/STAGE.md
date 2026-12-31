# The stage lemma: one scale placed exactly, and errors that do not grow (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_stage_lemma.md) · continues [`SCALES.md`](SCALES.md) (its §§1, 2, 5 and words) · **AA** = [`almost_all_B`](../../notes/proofs/almost_all_B_31dec.md), **SW** = [`switches_B`](../../notes/proofs/switches_B_31dec.md) · check [`stage_modes.py`](stage_modes.py) ([output](stage_modes.out))

## 0. What was found

**Errors do not grow from stage to stage.** The law of a stage is computed afresh from the numbers and places that are really there. It can absorb every small error except a few *modes*: the counts, and one sum (parents + leaves = places). Each of these can be steered inside the stage: the counts by how many nodes the stage takes, the sum by putting inner nodes a little further out or in. So an error that comes in is used up, and only the stage's own new random error goes out, which is smaller by a power of s.

**Lemma S (unrefereed), §3:** *behind the corner and away from the middle, each stage can be carried out exactly, and leaves the next stage a state as good as the one it received.*

For Target A of SCALES (degrees at most Δ, bare paths at most C) there remain: **Lemma K** (the corner behind the start), and **the last part**, from places of order N to the middle, where the finish of SW has to be fitted (§5). Lemma S does not use that bare paths are short.

![a graceful tree of 60 nodes built part by part, and its linear diagram](../../figures/scales.png)

*The picture of SCALES: one colour is one stage. "Exactly" means that each colour has a full range of lengths. (Found by a random search; an illustration of the order only.)*

### 0.1 Words (others as in SCALES)

| handle | plain meaning | example |
|---|---|---|
| stage j, s | s = s_j = s₀(1+κ)^j; its places are [s_j, s_{j+1}) | s = 1000, κ = 0.2: places 1000–1199 |
| due | to be used in this stage | number 480 due in stage j |
| in advance | a number or place used before it is due | a node at 1300 while places are near 1000 |
| dedicated | a future number or place set aside at random for one purpose of one stage; free again if not used | |
| end node | a node that cuts the tree into small pieces, or has a neighbour in another parcel | |
| kept leaf | a waiting leaf not matched at once, used for repairs, at last put far out | |
| mode | an error the leaves cannot absorb | too many low numbers |

### 0.2 Constants

δ, Δ given. λ = δ/4. ε small against λ; **κ = 10ε**; ω = ε/20 ≥ h, h the shift of Proposition 1 in SCALES. μ, η, C: positive constants depending on these only (C may grow from line to line). γ = 1/10. **a₀ > 0 tiny** against 1/1000 and 1/K, K an absolute multiple of Δ and of the growth constant K₁ below; ρ = s^(−a₀); P = s^(Ka₀); kept leaves: share s^(−4a₀). s₀ last.

**Sizes to remember:** in advance O(s^(1−a₀)); kept s^(1−4a₀); left over by the matching s^(1−1/1000) at most. Each is smaller than the one before by a power.

## 1. The ideal stage

By a law we mean densities at the scale s = 1; at scale s everything is stretched.

**Lemma 1.** *Let α = ½−ε, β = (1+κ)(½+ε+h). There are functions on I = [α, β], the same for low and high:*
* *U with μ ≤ U ≤ 1 and Σ_j U(t/(1+κ)^j) = 1 for all t > 0 (U = 0 outside I); a number t is in at most two of the stretched intervals, and U ≤ 1−μ if it is in two;*
* *c, with μ ≤ c/U ≤ 1−μ: the inner share;*
* *kernels K_I(x, y) (inner edges, x low, y high) and K_L(x→y) (parent x, leaf y, at opposite ends), living on x+y ∈ [1, 1+κ), bounded by C, with*

> ∫K_I(x, y)dy = 2c(x), ∫K_L(x→y)dy = rc(x), ∫K_L(x→y)dx = U(y)−c(y), and at each place inner edges 1−λ, leaf edges λ;

* *K_I and K_L (both directions) are ≥ μ on the core R = {x+y ∈ [1, 1+κ), |x−y| ≤ 2(ε−2ω)(x+y)}; and every x ∈ I has a set of measure ≥ μ of partners y in the core numbers I° = [α+4ω, β−4ω] on which they are ≥ μ.*

*Proof.* Restrict the law of SCALES Proposition 1 (offsets uniform on an interval of length 2ε) to places in [1, 1+κ). All sums are right, with U*(x) = the measure of its edges at x. U* is 0 at α and β, at least some μ₁ on I°, and I and (1+κ)²I do not meet, because (½−ε)(1+κ) = ½+4ε−10ε² > ½+ε+h. Only positivity near α and β is missing.

*Exchange.* Let O = [α, β/(1+κ)] be the overlap of this stage with the one before (length about 2ε). Let q on O consist of four bumps: + on [α, α+4ω], − next to it on the left of the centre of O, + right of the centre, − on the last 4ω, odd about the centre up to sign, the inner bumps so high that ∫q = 0 and ∫t·q = 0. (Odd: ∫q = 0. With outer bumps of mass 1 at distance d and inner ones of mass d/d′ at distance d′: ∫tq = −2d+2d′·(d/d′) = 0.) Give this stage ηq more on O and the stage before ηq less. In all: Q(t) = q(t)−q(t/(1+κ)) for our stage. It is positive on [α, α+4ω] and on [β−4ω, β], and has integral and first moment 0. New wanted sums: c = c*+½ηQ, U = U*+ηQ (r unchanged).
*Realising it.* For x in the two outer zones add the wanted amounts to pairs (x, y), spread evenly over y ∈ I° with x+y ∈ [1, 1+κ). There is an interval of such y of length ≥ ε: for x near α, y from ½+ε to ½+5ε; for x near β, y from ½−4ε to ½+3ε. Now all wanted sums are right up to O(η), and exactly right in the outer zones. The rest of the error, on I° and on the places, is orthogonal to the modes of §2 (each prescribed change has count 0 and moment 0). By Lemma 2 (its continuous form: all numbers present, s → ∞) it is removed by changing the kernels on the core by at most Cη. For small η they stay ≥ μ₁/2 there. ∎

**All numbers get a stage in advance.** *Before anything is placed, each number t chooses stage j with probability U(t/s_j), independently.* N_j is the set of numbers of stage j, at each end. *Typical* means, at each scale s ≥ s₀: all sums over N_j of the kernels (and of the finitely many products used below) are within s^(−1/3) of their means, relatively; and

> (T) for each end, each interval A ⊂ I°s of length ≥ ωs/8, and all d, d′ for which A+d, A+d′ ⊂ I°s: at least μ′s numbers x ∈ A have x, x+d, x+d′ all in N_j.

By Chernoff, scale s fails with probability at most exp(−s^(1/5)); so for large s₀ all scales are typical together with probability near 1. (T) stays true, with μ′/2, if at most μ′s/6 numbers are taken away.

## 2. The linear question

Let N_l, N_h be the core numbers due and Z the places due. Give the pairs of the core R equal weight 1/s. For functions f = (F on N_l, G on N_h, g on Z) let s(x, y) = F(x)+G(y)+g(x+y), and 𝓠(f) = (1/s)Σ_R s(x, y)².

**Lemma 2 (the modes, and nothing else).** *Under (T), and if at most e₀s places are missing: there are α, β₁, β₂ with F ≈ αx+β₁, G ≈ αy+β₂, g ≈ −αz−β₁−β₂, the sum of all squared differences being ≤ C·𝓠(f).*

*Proof.* Write S = Σ_R s². *One square.* Let A, B be intervals of length w = ωs with A×B ⊂ R (missing places: below). For |d| ≤ w/2, x, x′, x+d, x′+d ∈ N_l∩A and y, y−d ∈ N_h∩B:

> [F(x+d)−F(x)]−[F(x′+d)−F(x′)] = s(x+d, y−d)−s(x, y)−s(x′+d, y−d)+s(x′, y),

as x+d+y−d = x+y. Square and add over d, x, x′, y: each s-value occurs at most Cs² times. For fixed d, x there are at least cs² pairs x′, y. So with G₀(d) the mean of F(x+d)−F(x) over x,

> Σ_d Σ_x (F(x+d)−F(x)−G₀(d))² ≤ CS.  (1)

*G₀ is linear.* For d, d′ ≥ 0, d+d′ ≤ w/2, take the mean over the ≥ cs numbers x with x, x+d, x+d+d′ present: Σ_{d,d′}(G₀(d)+G₀(d′)−G₀(d+d′))² ≤ CS. Choose H between w/8 and w/4 with Σ_{d≤H}(G₀(d+H)−G₀(d)−G₀(H))² ≤ CS/s. Let ḡ(d) = (1/H)Σ_{h=1}^{H}(G₀(d+h)−G₀(h)), 0 ≤ d ≤ H. Then Σ_d(ḡ(d)−G₀(d))² ≤ CS/s, ḡ(0) = 0, and ḡ(d+1)−ḡ(d) = (1/H)(G₀(d+1+H)−G₀(d+1)) = (1/H)(G₀(H)+r_d) with Σr_d² ≤ CS/s. So |ḡ(d)−αd|² ≤ (1/H²)·H·CS/s, α = G₀(H)/H, and in all Σ_{d≤H}(G₀(d)−αd)² ≤ CS/s.
With (1), F₁ = F−αx has Σ_{x, d ≤ H}(F₁(x+d)−F₁(x))² ≤ CS. So on each interval of length H/2, F₁ is constant up to a squared error CS/s in total; neighbouring intervals overlap, there are boundedly many: F is affine on A. In the same way G is affine on B, and the display with (d, x, y) alone shows that the slopes agree.
*All of R* is covered by boundedly many such squares, each overlapping the next in a square of side w/2; so the constants agree. Then g(z) is the mean of s−F−G over the ≥ cs pairs at z. As S = s𝓠, the errors are C𝓠. *Missing places:* pairs at missing places are left out; for e₀ small each count above keeps half its size. ∎

*For leaf edges* there are two systems, parent low and parent high, joined by the same places. So F, G, F′, G′, g with F ≈ αx+β₁, G ≈ αy+β₂, F′ ≈ αx+β₃, G′ ≈ αy+β₁+β₂−β₃: **four modes; for inner edges three.**

*Checked* by eigenvalues for random sets with s = 100 to 800: exactly 3 and 4 zero modes, and the next eigenvalue stays at 0.034 for s = 200, 400, 800. This was the expected result, written down before the run.

**Lemma 3 (the exact law of a stage).** *There is e₀ > 0 such that for s ≥ s₀ the following holds. Let N_l, N_h, Z be a typical set of numbers due and the places [s, s_{j+1}), after adding or taking away at most e₀s elements in all (added numbers in I°s). Let whole numbers m_l, m_h (inner nodes at each end), M (inner edges), n_l, n_h (leaves at each end) be given with*

> |N_l| = m_l+n_l, |N_h| = m_h+n_h, |Z| = M+n_l+n_h,  (2)

*each within e₀s of the value of the ideal law. Then there are c on N_l ∪ N_h, i on Z, J_I and J_L ≥ 0 with*

> Σ_{N_l}c = m_l, Σ_{N_h}c = m_h; Σ_yJ_I(x, y) = (M/m_l)c(x) for low x, (M/m_h)c(x) for high x; Σ_yJ_L(x→y) = (n_h/m_l)c(x) or (n_l/m_h)c(x); Σ_xJ_L(x→y) = 1−c(y); at place z inner edges i(z), leaf edges 1−i(z);

*μ/2 ≤ c, i ≤ 1−μ/2; all J ≤ C/s; J_L is 0 or ≥ 1/(Cs).*

*Proof.* Start from c° = c/U, i° = 1−λ, and K(x/s, y/s)/(s·U(x/s)U(y/s)) on the pairs of numbers present. By typicality all sums are right up to e₁ = C(e₀+s^(−1/3)). (A lost or added element changes a row sum by O(1/s).)
*Steering.* For the leaf and the inner system to be solvable, the wanted sums must be orthogonal to the modes. The counts: these are Σc = m_l, m_h, Σi = M and (2). Get the first ones by adding constants O(e₁) to c at each end and to i. The slope α asks for

> (inner) (M/m_l)Σ_low c·x+(M/m_h)Σ_high c·y = Σ i(z)z,
> (leaves) (n_h/m_l)Σ_low c·x+(n_l/m_h)Σ_high c·y+Σ(1−c)·(number) = Σ(1−i(z))z.

Both are right up to Ce₁s². Add τ₁·(t−mean) to c at both ends: the *sum* of the two left sides changes by τ₁·Σ(M/m+n/m−1)(t−mean)², and M/m+n/m−1 is about 2+r−1 > 1; the total of the right sides, Σ_Z z, does not change. So a τ₁ = O(e₁/s) makes the sum of the two equations right. Then add τ₂·(z−mean) to i; this makes the first right, so both. The counts are not touched. All changes of c, i are O(e₁).
*Solving.* Numbers outside the core: add what is missing evenly to their pairs with K ≥ μ, partners in the core. The rest β is O(e₁) at each core number and place and orthogonal to the modes. The operator (Lf)(v) = (1/s)Σ_{e∋v}s(e) is symmetric with ⟨f, Lf⟩ = 𝓠(f), its kernel is the space of modes (Lemma 2). So Lf = β has a solution orthogonal to the modes, ‖f‖₂² ≤ C⟨f, β⟩, ‖f‖₂ ≤ C√s·max|β|. For single values: (degree of v)/s·f_v = β_v−(1/s)Σ(two other values), and the last sum is at most (C/s)Σ|f| ≤ (C/√s)‖f‖₂ ≤ C·max|β|. So |f| ≤ Ce₁ everywhere; add s(e)/s to J on the core. For small e₀ all stays ≥ μ/2 times 1/s there. ∎

**Answer to the linear question.** *The map "incoming error → outgoing error" is zero.* Counts and sum are steered in the stage itself; every other error is absorbed by the leaves. The law needs the incoming error only to be below the constant e₀. What goes out is the new error of §4.

## 3. The lemma

**The order and the sides.** Take the order of SCALES Lemma 2, with its parcels (connected, about √s nodes). *Each parcel tosses a coin* which of its two colours is at the low end. A window of κs nodes has about √s parcels; so in every window the numbers of low and high inner nodes, waiting leaves, parents' leaves agree up to s^(4/5), except with probability exp(−s^(1/20)). An edge between two parcels may then join two numbers at the same end; it gets a *short* length.
**Waiting leaves:** in each window choose leaves at random with the share that the ideal law wants (there are at least δ/2 = 2λ), and a further share s^(−4a₀) of the leaves as **kept** leaves; both only with their neighbour in the same parcel, not an end node.
**Dedicated** elements: for each stage j and each of the purposes (E1), (E2), (O1), (O2), (F1), (F2) below, each number in [s_{j+1}α, 2s_j] that is due later than j, and each place in [s_{j+1}, 4s_j], is dedicated to it with probability ρ, independently, and to at most one purpose.

**State at the start of stage j:** all places below s_j are used; all numbers of stages < j are used; in advance have been used only numbers and places dedicated to earlier stages; all edges between nodes placed are used, except those of the kept leaves of stage j−1, which have no numbers yet; short lengths ≤ 4s_j in use: at most s^(3/5).

> **Lemma S.** *Let s₀ be large, all random choices above typical, s₀ ≤ s = s_j ≤ N/100. From a state at the start of stage j one can get to a state at the start of stage j+1 by placing the next nodes of the order.*

*What is in advance is at most Cs^(1−a₀) at each scale,* always: only dedicated elements are used, and an element is in the range of O(1/κ) stages. **So the error coming in is never more than s^(−a₀)·C, whatever happened before.**

*The counts.* The stage takes n′ nodes (without end nodes and kept leaves), and let p be the number of its pieces (§4.1). Inside pieces and at waiting leaves there are n′−p edges. Take n′ so that n′−p = |Z|, the number of places due and free. Are there n′ numbers due? *Count from the very beginning:* the nodes placed up to the end of the stage number (edges with both ends placed)+(components). The edges have used all places below s_{j+1}, those in advance and the short ones. The numbers of stages ≤ j number s_{j+1}+O(s^(2/3)) (typical). So numbers and nodes agree up to O(s^(1−a₀))+(components), and there are at most C√s components. *This is a statement about the total, so these differences do not add up over the stages.* Move the surplus: take that many numbers from stage j+1 (in I°s, evenly spread), or give them to it. The same for low and high separately. Then (2) holds.

## 4. Proof of Lemma S

### 4.1 End nodes

*Pieces.* As AA 4.1, inside each parcel, with L = s^(1/2−γ): cut nodes, all their lowest common ancestors, and all nodes with a neighbour in another parcel or outside the stage's window are **end nodes**. There are at most Cs^(1/2+γ). The components of the rest are the pieces: at most L nodes, at most two edges to end nodes of the same parcel, going from different end nodes.

*Placing them, first of all,* one after the other. An end node w gets a number y in [1.2s, 1.9s] at the end its side asks for, **y dedicated (E1)**, so that for each neighbour already placed, on g: if g is at the other end, g+y is a free place dedicated (E2); if at the same end, |g−y| is a short length not used so far. As y ≥ 1.2s > s_{j+1}, all these places are in [1.2s, 4s]: future. *Choices:* at least cρ^(Δ+1)s by typicality. (For at most Δ given numbers g the conditions concern different elements.) Used so far: s^(1/2+2γ) elements at most, each spoiling O(1) values y. So there is always a choice. Short lengths: O(√s) edges between parcels for each stage. ∎ (For s ≤ N/100 the short lengths are far from the places in use.)

### 4.2 The pieces

Lemma 3 gives the law for the actual N_l, N_h, Z. We follow AA §§4.2–4.7, with n replaced by s, one piece at a time. Differences:

| AA | here | why it is enough |
|---|---|---|
| numbers on one line, J_I(x, y)/2c(x) | x low, y high or the reverse, J_I(x, y)/((M/m)c(x)), m = m_l or m_h | the walk keeps the law c/m_l at the low, c/m_h at the high end: Σ_x(c(x)/m_l)·J_I(x, y)m_l/(Mc(x)) = c(y)/m_h |
| A = 1−μc, B = 1−μI−hooks | A_l = 1−μ_lc with μ_l the share of the low inner nodes placed, A_h alike; B = 1−μ_E·i, μ_E the share of inner edges | c, i ≤ 1−μ/2, so A, B ≥ μ/2: **nothing runs low**, Σq_C ≤ 3 |
| hooks, pairs, spares | none | |
| factor ι(\|y−g\|) for an edge to S | factor χ_g(y) = ρ^(−1) if g+y is dedicated (O1) and free, otherwise 0 | below |
| tests R, F, H with versions (g), (g, g′) | the same, for each end | start values 1, 1, i(z) by Lemma 3; the versions by typicality of (O1), up to ρ^(−2)s^(−1/3) |
| tests (S1) | the same with J_L/((n_h/m_l)c(x)(1−c(y))(1−i(z))) and V the number of waiting leaves | |
| (S2′)–(S4′), open places, parity | not needed | |
| new | (Q1) kept leaves, §4.4 | follower tests, as those of AA for spares |

*An edge from a piece to an end node* at g ∈ [1.2s, 1.9s] has a place g+y in [1.6s, 2.6s]: it is **not due**, so it competes with nothing in this stage. It only has to be dedicated (O1) and free. χ_g ≤ ρ^(−1) ≤ P, so AA 4.5 ("each node is at a given number with probability at most P/s") holds. The set (O1) is random and was fixed before; at most Cs^(1/2+γ) of its elements are ever used, against ρs. So for every x

> Σ_y J_I(x, y)/((M/m)c(x))·ι(y)ι(x+y)·χ_g(y)

is a core test with start value 1. By it, the child of a top node has again the law c/m up to a factor 1±O(e), as in AA 4.6. *This is why dedicated places are used: "free places" alone would bend the law of the pieces by s^(−a₀), and this error would come out again.*

*Is the independence right?* The law of Lemma 3 depends on N, Z, so on dedicated sets of *earlier* stages and on what was used of them. It does not depend on the sets (O1), (O2), (E), (F) of stage j. So their typicality may be asked for all states: for a fixed law, x, g, the sum above fails with probability exp(−s^(1/4)). *But the number of possible laws is too large for a union.* Instead: reveal the sets dedicated to stage j only when stage j begins. They are then independent of the law. (The numbers of stage j and which elements are due later are known; the choice for stage j is a fresh coin on those not dedicated to earlier stages.) Stage j fails with probability at most exp(−s^(1/5)), given the past; over all stages this adds up to less than 1.

*Result* (AA 4.7): e_T ≤ C·P·s^(−γ)·e^(3K₁). So all pieces are placed and all tests are within s^(−γ/2) of their ideal values, with the ideal values those of the *exact* law of Lemma 3.

### 4.3 The leaves

Left are the waiting leaves (kept ones apart), as many numbers due, and as many places due. The triples (slot x, number y, place x+y) with J_L > 0 have the weights w = J_L(x→y)/((n_h/m_l)c(x)(1−c(y))(1−i(x+y))), between 1/(Cs) and C/s. By (S1) all sums of w are 1±s^(−γ/2). Thin out with probability w·s/C and apply Theorem EGJ (SW §2) with r = 3: any two elements are in at most Δ triples. **All but s^(1−1/1000) elements of each kind are matched.** The weight functions of (Q2), (Q3) below are given along.

### 4.4 Pushing outwards

Kept leaves: about s^(1−4a₀) of this stage and as many of stage j−1, on parents with numbers. All steps are made one after the other. Left over are at most s^(1−1/1000) slots, numbers, places. A left-over slot joins the kept leaves.

**A place z ∈ [s, s_{j+1}) is left over.** Take a kept leaf with parent on x (at either end) such that y = z−x is a number of stage j+1 dedicated (F1), free, in [(½+4ε)s, (½+5ε)s] or a little higher, at the other end. Then x = z−y lies in [(½−5ε)s, (½+6ε)s]: in the numbers of stage j−1 or j. *Choices:* (Q1) Σ_xV*(x)·1[z−x ∈ (F1)] over kept leaves is a follower test (for those of stage j−1: made in stage j−1 for all z ≤ s_{j+1}, with the set (F1) of stage j revealed at its beginning, so by Chernoff): at least cρs^(1−4a₀) = cs^(1−5a₀). At most O(s^(1−1/1000)) are spoiled. ✓.

**A number y due is left over,** y = υs at one end. If υ ≥ ½+4.5ε: take a kept leaf of this stage with parent on x ∈ [(½+5.6ε)s, (½+5.8ε)s] at the other end (the core numbers end at β−4ω ≥ ½+5.8ε); x+y ≥ (1+10.1ε)s > s_{j+1} = (1+10ε)s. Ask that the place x+y is dedicated (F2) and free. Choices again ≥ cs^(1−5a₀).
If υ < ½+4.5ε, move the gap outwards first. *One switch:* a kept leaf with parent x such that z = x+y is due and was matched to a leaf edge {x₂, y₂, z} ∈ M with y₂ ≥ y+ε s/2, on the same end as y. Give y to the leaf at x, with place z. Free are now y₂ and the slot x₂; x₂ becomes a kept leaf. *That there are such x, y₂:* in the core y₂ may be up to z/2+(ε−2ω)z, about z/2+0.9ε, and up to ½+5.8ε. For υ near ½−ε take x near ½+5ε: z = 1+4ε, y₂ up to ½+2.9ε. For υ = ½+4.5ε: x near ½+5ε, z = 1+9.5ε, y₂ up to ½+5.6ε. In between z/2+0.9ε ≥ y+ε whenever x ≥ y+0.3ε, and there is always an interval of such x with z due. (Tried by a program for ε = 0.01 and 0.003: at most two switches are needed when the best one is taken.) *How many:* (Q2) for each y, the weight function counting the triples {x₂, y₂, z} with a kept leaf on z−y and y₂ in the range has a total of at least cs^(2−4a₀) over all triples (follower test with two parameters); so by EGJ at least cs^(1−5a₀) of them are in M. After at most 11 switches υ ≥ ½+4.5ε. Each step spoils O(1) choices for each later one. ✓.

**The kept leaves of stage j−1 that are still there,** with parents on x ≤ 0.6s: each gets a number y ∈ [1.2s, 1.9s] of its opposite end, with y dedicated and x+y dedicated and free (purposes (O2), (F2) with separate halves): cρ²s = cs^(1−2a₀) choices, and only O(s^(1−4a₀)) elements are used. ✓

Now all places below s_{j+1} and all numbers of stage j are used exactly, in advance only dedicated elements, and the kept leaves of stage j wait for stage j+1. This is a state at the start of stage j+1. ∎

### 4.5 Why nothing piles up: the whole count

| quantity | size at scale s | adds up over stages? |
|---|---|---|
| used in advance | ≤ Cs^(1−a₀) | no: only O(1/κ) stages reach a scale |
| nodes minus numbers due | O(s^(1−a₀)+√s) | no: computed from the beginning (§3) |
| low minus high | O(s^(4/5)) | no: the same |
| sum of parents and leaves minus sum of places | O(s^(2−a₀)) | no: steered to 0 in each law by c |
| kept leaves | s^(1−4a₀) | no: gone after one more stage |
| short lengths | O(√s) for each stage | yes: O(√s) in all, as √s_j is a geometric sum |
| chance of failure | exp(−s^(1/20)) | yes: small for large s₀ |

## 5. What is still missing for Target A

1. **Lemma K:** from the zigzag start to a *state at the start of a stage*. The state now asks for less than SCALES §5: the numbers due must be a typical set with density U near the corner. Open edges at the start's path cause no trouble later: their far ends are end nodes, and their places are at 1.2s or more. A new view of the corner: old nodes with open edges take the role of kept leaves.
2. **The last part,** from s = N/100 to the middle. The width goes over from growing to constant; short lengths and places in use come near each other; low and high meet. Then the finish of SW, whose conditions (S1)–(S4) and parity are to be checked for the last window. I expect no new idea, but it is not written.
3. SCALES Lemma 2 and Proposition 1 are with the referee.

**Larger degrees:** Δ enters only through ρ^(Δ+1) in §4.1. A node with many placed neighbours can be avoided by a better order. Not done.

**Method and credit.** The random placing: Adamaszek, Allen, Grosu, Hladký, as in AA. The matching: Ehard, Glock, Joos. Repair scale by scale: iterative absorption (Barber, Kühn, Lo, Osthus). Step "G₀ is linear" is the usual stability argument for Cauchy's equation (Hyers–Ulam).

## 6. For the referee

1. **§4.2, the paragraph on independence:** the dedicated sets of stage j are revealed at stage j. Which numbers are due when (the sets N_j) is fixed at the beginning; Lemma 3 needs of them only typicality for fixed kernels and (T).
2. **Lemma 3, steering:** two sum conditions, two free slopes.
3. §3, the counts: that the surplus is a statement about totals.
4. §4.4, the ranges in units of ε; and that the switches stay in the core.
5. Lemma 1: the continuous form of Lemma 2 is used there before the discrete one; neither uses Lemma 1.
