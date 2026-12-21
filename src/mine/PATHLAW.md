# The path law: 0, 1, 2 or for ever

**Statement.** Take any graceful line and any dot v on it. Hang a bare path on v, one dot at a time, each new dot on the one
before, each by a sorted-gap insert (README §24, T2). Then either the path can grow **for ever**, or it stops after **at most 2**
dots. It grows for ever exactly when v is at one of the **special places**:

* v is an **end dot**, or
* some gap lies under **every** bracket (a *common gap*) and v is one of the two dots of the length-1 bracket.

**Status:** argument written below, **not refereed**. Checked by computer on every graceful line with m = 4 to 13 dots, every dot
(8,733,628 lines at 13): no exception (`./path 13 8`). Found by mining the scratch store, not by looking for it (WRITEUP §3).
Not searched for in the literature.

**Why it matters.** Every move class of the notebook (T, N, B, A) hangs its leaves on old dots, so when all that is missing is one
bare path, only single inserts are left. Hence, in every class: *if a line lacks only one bare path of 3 or more dots, it can be
finished exactly when that path hangs at a special place.* No search is needed.

## Setting

A line has m dots on slots 0..m−1 and one bracket of each length 1..m−1. Gap g lies just before slot g. A leaf goes into gap g on
dot v iff the brackets over g are exactly the k longest (g is *sorted with count k*) and the new bracket has length m − k. After the
insert the k longest are each one longer, the others are unchanged.

```
          c's bracket, length d
      ┌───────────────────────────────┐
 …P…  c  [ J: the D−1 dots after c ]  | …  v  …
                                      h  = the gap for e, D away from c
      └───────────────────────────────┘ length D, once e is in
```

## For ever, at the special places

* **End.** v on slot 0: hang c outside the far end. It is again an end dot. Repeat.
* **Shortest bracket.** Let g be a common gap. It lies inside the length-1 bracket, so g is *the* gap between its two dots a, b, and it is
  sorted with count m−1. A leaf c on a goes there with length 1. Every old bracket now passes over c, so the gap between a and c
  is under every bracket, and a–c is the new length-1 bracket. So c is again at a special place. Repeat.

## Never more than 2, elsewhere

Suppose v is not special, and c goes in on v at gap g, sorted with count k₀, so its bracket has length d = m − k₀. Mirror the line so
that c is left of v. Call the new line L₁ (m+1 dots). In L₁:

* (1) The k₀ longest brackets, lengths d+1..m, pass over c. c's bracket is next, length d. All brackets shorter than d do not pass over c.
* (2) c is not special. If c were an end, v would be the other end (the longest bracket joins the ends). If c were on the length-1
  bracket then d = 1, k₀ = m−1, and g was a common gap with v beside it, so v would have been special.

**Step 1: the next dot e goes in between c and v.** Let e go into gap h of L₁, sorted with count k; its bracket has length D = m+1−k, and the
k longest brackets of L₁ have lengths D..m. Suppose h is not under c's bracket. Then k ≤ k₀, so D ≥ d+1.
If k = 0 then h is an end gap and D = m+1, so c is the opposite end, against (2). So k ≥ 1, and the bracket of length D passes over h.
By (1) it also passes over c. But h is D slots' reach from c: from c to the first dot beyond h is D slots. So a bracket passing
over both c and h joins a dot before c to a dot at or beyond that one, and has length at least D+1. Contradiction. So h is under
c's bracket, k ≥ k₀+1 and D ≤ d.

**Step 2: what the dots near c look like.** Let J be the D−1 dots between c and h.

* (3) Brackets shorter than D do not pass over h (h is sorted). They also do not pass between c and J: by (1) only brackets of length ≥ d do.
  So a bracket shorter than D with one end in J has both ends in J, and has length at most D−2.
* (4) J is not empty. If it were, D = 1 and k = m, so every bracket of L₁ passes over h, which is next to c. All of them but c's pass over c by
  (1), so their number is k₀ = m−1 and d = 1, against (2).

**Step 3: no third dot.** Put e in; call the line L₂ (m+2 dots). The brackets of length ≥ D grew by one, the bracket c–e has length D.
Now try f on e. The parent c was not special in L₁ (2), so Step 1 applies to c, e, f: f goes into a gap h′ between c and e, under
the bracket c–e. Its bracket has length D′ ≤ D. Let J′ be the D′−1 dots between e and h′; J′ is part of J. By (4), applied to c, e, f, J′ is
not empty.

* Brackets longer than D pass over e and over h′ (their number is the count of e's gap, and h′ has a larger count), so none ends in J′.
* c–e does not end in J′.
* Brackets shorter than D′ with an end in J′ stay inside J′, by (3).
* Brackets with length from D′ to D−1 are the only ones that can join J′ to the rest. The tree is connected and J′ is not everything, so
  there is one, so D′ ≤ D−1. *All* the brackets with these lengths pass over h′, but not over e; so each of them has its end
  between h′ and e, that is, in J′. In particular the bracket of length D−1 has an end in J′, so in J.
* That bracket is shorter than D, so by (3) it has length at most D−2. Contradiction. ∎

## Two corollaries

1. **Handle certificate.** Let exactly one placed dot v wait, for exactly one child c, whose only child is e, whose only missing child is f. If v is not
   special the line is dead, in every class. (The next three moves are forced to be c, e, f.) After f anything may follow.
2. **Legs must be braided.** In a chain of any class, three consecutive single inserts, each hanging on the dot placed just
   before, happen only when the first of them hangs at a special place. So a spider leg whose tip is not at a special place grows by at
   most 2 dots before the build has to turn to another leg.
