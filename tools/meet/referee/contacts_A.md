# Referee A on the contacts (1 Jan 2027 UTC)

**Verdict. [Lemma C](../../../notes/proofs/contacts.md) passes with five repairs, all small; I found no circle and nothing that changes an exponent or the number of passes. Lemma Q holds with the stated power once "4H single objects" becomes a constant times H. Two repairs matter most: windows at a *listed* site cannot be asked for singly as §5.4 says, but there are so few that they can simply not be used (C1); and ω must be fixed in advance, not read off the tree, or "finitely many lists" is not true as written (C2).** The helm's question on §5.5: yes, its own count covers the one-hub pass; it is redone below.

One AI reader, one pass; not a reader B. Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§2, 4.1, 4.4, 13 to 16 read, nothing of his run or copied; his Lemma 4.2 taken as stated. The opening is taken as in [reader B's version](../../../notes/proofs/opening_B.md), which appeared during this unit; I used its statement and its item 5, and did not referee it. Parity is its §10, not judged here.

## To repair

| | where | what is wrong | repair |
|---|---|---|---|
| C1 | §5.4, "even at a listed site" | The mark of a and the test "length a−cᵢ is free as a single" hang on the same choice: if a is marked, the pair (i, a) is not authorised, so the length is free more often. Lemma Q needs disjoint choices within a row, and its own last rule drops such rows. So at a listed site every open window is dropped, not "asked for singly". In a toy with shares 0.45, 0.2, 0.1 both happen 3.2 times as often as independence says ([program](work_contacts_A/window_at_listed.py)) | List the sites first (this uses contacts, not windows), then take the m₀ windows at unlisted sites only. Count in step 3 |
| C2 | §5.4, "why finitely many lists"; opening, "ωH = c₀δ²Q" | Q and S/n come from the tree. Then ω, and with it ν, I and λ_I, take a continuum of values, and a smallest λ_I need not exist | Fix ω per route, with that route's own q: **ω := 0.9·c₀δ²qα** in A (q = 1/10) and B (q = 1/(10L)), where S = ⌊αn⌋; **ω := c₀δ²qα/2** in C. Then ωH ≤ c₀δ²Q. Item 5 still fits: B needs g ≥ about 4.5·10⁴L²/(c₀δ³) and has 5·10⁴; A needs ρ ≥ about 840Λ′/(c₀δ³) and has 1000; in C θ comes later. (Not the smallest q over all routes: that of C is far too small for A and B) |
| C3 | Lemma Q, "at most 4H single objects", "one of them its piece" | The reserve's rows go through the same selection (Folz Lemma 4.2(iii)). They have no piece, and an entry there has several objects, one per use | "at most C₀H single objects, total weight of rows at most C₀H, C₀ from the reserve". Then c = c(K, e, C₀) |
| C4 | §5.5, supplies | Lemma 1 of the supplies speaks of its *own* windows, so its separation from 𝒞 and its count of 𝓛 cannot be cited for the windows at h | The count in §5.5 is right; say "run the coins of Lemma 1 with the windows at h in place of its own". Written out below |
| C5 | §5.3, "(2H/I)·2K₀ nodes and edges" | nodes and edges together are up to 3K₀−1 per piece | "at most ωH/20 nodes and ωH/10 edges", or I = ⌈60K₀/ω⌉ |

## Step 1. Lemma Q

Folz's Lemma 2.1, written out by me with constants, then compared. s is the step, P = (sλ)^(−K), N ≤ (C₀+2)H+2H/λ the number of objects.

| item | my value | contacts.md |
|---|---|---|
| dropping single objects below s | C₀sH | right up to C₀ |
| dropping pair objects below sλᵢ | Σ 2H·sλᵢ ≤ 2sH, as Σλᵢ ≤ 1. It works because λᵢ is the share *before* pieces are given up | right |
| mean of Z in the first step | exactly load/chance ≤ 1, as the choices in a row are disjoint | right |
| variance, shared tests | for a fixed row, the rows with non-zero covariance contain one of at most K(b²+1) other objects: total weight K(b²+1)κ. One product is at most P, the other has mean 1. Var ≤ PK(b²+1)κ/(chance of x) | below his 2P³Kb²κ: right |
| growth over m rounds | at most (1−s)^(1−K) each; m = ⌈log(1/s)/s⌉ rounds stay below s^(−3K) for small s | right |
| independence in a round | fails with chance at most C_K·s·P′κ, the row's own attempt included; so Var ≤ C_K·P′κ | right |
| excess | N·(m+1)·√Var; with κ = cλ^(3K+2)/b² the root leaves a factor λ, which cancels 1/λ in N: O(√c)·H | right, **power 3K+2 confirmed** |
| collisions | s²ΣD² per round, ΣD ≤ K·(total weight), no 1/λ | right |
| what is left at the end | O(s)H | right |
| one outcome good for all | each choice changes a tracked sum by at most a constant that may depend on λ, b, K; error of order √(H log H) | right, H last |
| rows whose own tests are shared | at most N·b² pairs, load κ: O(c)·λ^(3K+1)·H | right. Unlisted contacts with number and length in one block are paid here |

So "small" depends on K, e, λ, b (and C₀) only. In 300 small random systems with shared tests the exact variance, over all outcomes, stays far below the bound ([program](work_contacts_A/variance.py)).

## Step 2. Order

*Does anything in K₀, ω, τ or the reserve look at λ or β?* Many hubs: **no.** ν, e, I use K₀, ω, ρ; W, b and κ use λ and things to its left; C₂ uses τ, which is earlier. One hub: β enters τ, g₀, α and λ₀ as an *input*, and the many-hubs pass reads nothing back.

*What makes the lists many, in the many-hubs pass:*

| choice | values | depends on the tree otherwise? |
|---|---|---|
| g | at most 128/η+1 | no |
| route A, B, C | 3 | no |
| kind of window | 2 | no |
| type of exchange I, II, III (not named in the text) | 3; the masses are bounded through η anyway | no |
| even nodes rare or not | chosen first, in the opening's §10 | not checked |
| ω, through Q and S/n | a continuum | **yes, as written**; one value per route and g after C2 |
| θ, D\*, K₀ | fixed by the above | no |

*Ladder.* Right: I disjoint steps, one with at most 2H/I contacts; its pieces leave, and no site is left with share between λ_{j+1} and λ_j. In the one-hub pass h is not on it: its share stays above β/2 > λ₀. C = 3K+6 is right (b² costs four powers of λ).

## Step 3. Sections 5.4 and 5.5

**Many hubs, after C1.** There are at most 1/λ_j listed sites. Each has fewer than βn ≤ 2βH ≤ λ_I·H candidates. So at most

> (λ_I/λ_j)·H ≤ c₁λ_j^(C−1)·H

windows are at listed sites: tiny against the ηn/600 of the supplies. The ladder step gives up at most ωH/20 more. So m₀ = ⌊τH⌋ windows at unlisted sites remain, with τ as before. There the pair (a, a−cᵢ) has load at most C₂·λ_I, small as the text says. *The supplies need not say where the contacts are:* w(h) < βn holds for every node, hence for every site.

**One hub: the count redone.** It cites no window of the supplies' lemma.

| step | parents at h |
|---|---|
| neighbours of h with a leaf and degree at most d₀ | at least βn |
| less those that are sites, removed, next to a removed node, or have only leaves that are sites; losses below βn/8, each costs at most 2 | at least 0.75βn |
| no two are adjacent (T is a tree), so no colouring is needed | 0.75βn |
| coins with chance 1/(2d₀) at the candidates for 𝒞; h is a site and has no coin; each window hangs on at most d₀+1 coins | 0.367βn on average, so at least βn/3 for n large |
| used: m₀ ≤ τH ≤ βH/10 | enough |

Each of these parents has h as its only site neighbour. 𝓛 loses at most d₀m₀ leaves; with τ ≤ η²/6400 that is at most ηn/20, so more than ηn/10 stay. 𝒞 and its weight do not change.

**One feeder.** Lemma O2 never needs a second one. Since reader B this is a clause of the lemma, *one feeder on local 0*. It fits with σ = β: a parent of a leaf next to h is no leaf and has degree at most 320/η. I had checked the same points on version 2 before seeing it:

| item | with h alone |
|---|---|
| route C excluded | yes: h has degree at least βn > s′n, as g ≥ 100/β |
| enough neighbours to feed | not good: at most 4n/g ≤ 0.04βn; in large pieces or with a node of E: (1/K₁+θ)n; with a centre: 4S. At least βn/2 stay, more than 3S for α small after β |
| route A, "rich" | the parents are no leaves and light, by g₀ ≥ (320/η)³ |
| local 0 | left 0 in route A; left X = 1 or 2 in route B |
| jumps, fillers | none |
| places | route B with one feeder, as pure arithmetic, both starts, S up to 10⁶: each place paid once ([program](work_contacts_A/one_feeder.py)) |

*The pair at h.* Right. With h on local 0 the length of an open window's contact is a itself, and all open windows are at h, so ordinary demand and supply for lengths fall by the same marks. It needs *all* windows at h, which the text has. Exchange nodes and leaves with a contact at h are ordinary pairs, and their tests avoid the marks of A.

## Step 4. The rest

| item | result |
|---|---|
| §5.1: cᵢ ≤ 160Λ′/λ | right. The opening's item 6 is now 20jΛ′ for 40jΛ′, so 80Λ′/λ holds |
| loss at borders | at most Σcᵢ·2λᵢ per border, νH in all: right |
| the intervals fit | (1+η/4)(1−0.8η) < 1: right |
| no entry given twice | right; no case in 60 draws of my toy |
| b ≤ C·b₀Λ′/(λ²ν) | right |
| exchange nodes with contacts | right: node by node the weight of a number is (1+O(τ/η³))/H |
| §5.2 | right: every other pair of entries has load O(1/H) |
| first test | re-run, same figures; for each J one of the two ways works |
| hubs joined by nodes f | right: w(f) ≤ D\* < βn |

## What may be claimed

After C1 to C5: *in the middle case the edges at busy hubs can be handled by one of two passes, each a list of constants in one direction; β is the least of finitely many numbers that depend on η alone.* Status until a reader B writes it: **a written argument, passed by one referee with repairs**.

Not to be claimed: that the middle case is done or the tower gone. This page still needs a reader B. C2 touches the opening's line on ω, and its §10 should be read with C2 in place. I did not check the heights in §6.
