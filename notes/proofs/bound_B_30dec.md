# Reader B on the bound without Fourier analysis: the attack, written first (30 Dec 2026)

The clean proof follows in this file.

## 8. The attack: trying to break it
Written and committed before the clean proof. **No break found.** Section and step numbers are those of this file. → marks what is said or done differently from `BOUND.md` because of it.

**(1) Free nodes with two neighbours.**
* *Does numbering v and w together spoil the independence of the rest?* Identifying v with w and deleting u turns T into a tree T\*. Its edges are the edges of T away from I, and their values are those of T\* plus fixed constants. So they are independent and uniform, also when a neighbour v of one free node is joined to a neighbour of another.
* *Is the condition (C) ever out of reach?* A merged node has coefficient −8 and a leaf −1 or −3; these have no common factor, for every k, also when 2 or 3 divides k. So P(C) = 1/k exactly. Listed in full on small trees (`small.py`).
* *Do the pairs exist for every shape of the excess?* The odd excess lengths are paired off along the path 0, 1, …, k − 1, using each length at most twice. The moves use each length at most 8 times more. The excess is at least 12 everywhere.
* *k = 2:* the pair {1, 0} has two possible tops, 1 and 0, and they ask for different free nodes. → A pair carries its top as a label.

**(2) Even k.**
* 2Z ≡ 2Σz does not give Z ≡ Σz. The other half of the cases is real: with the other admissible number of moves the construction fails 60 times out of 60 (control in `small.py`).
* It is repaired by m → m + k/2, which keeps t₁ mod k and shifts Z by k/2. Both values lie in k ≤ m < 2k. This needs t₁ ≡ n₁ mod 2, which is (C) read mod 2.
* → The sign in 2Z ≡ 2Σz + n₁ − t₁ is corrected here, as referee A noted.
* It is not enough that the leftover nodes as a whole add to 0: **each** class h must have a multiple of k nodes left and sum 0. Class 1 is arranged through one pair P; class 0 then follows.

**(3) c near k.**
* c enters in one place: how evenly the free leaves' patterns are spread (section 5, step 1). The variance there is at most cq/k, so q ≥ 8ck ln(8k²) is needed and is enough, up to c = k − 1. The proof never needs c < k; only the corollary does.
* When nearly all nodes are leaves, R is small and the numbers on R alone are far from "n/k each". Only N and M are used; their mean is q/k and their variance at most n/k, however small R is.

**(4) The outside inequality.** `BOUND.md` uses Chatterjee's inequality for random matchings, cited from memory. → It is not needed: the swap lemma of section 2 does the same without chance, in ten lines. I did not open Chatterjee's paper.

**(5) Constants.** The tightest places are the supply of free nodes against the demand of the excess, in section 5 (0.96 of what is allowed at 5·10⁴) and section 6 (0.73), and the patterns (equality at 144).
