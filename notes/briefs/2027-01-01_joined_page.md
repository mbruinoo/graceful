# Brief: the joined page for the middle case

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one, **a session that has read none of the parts** (the writing is the first check of the joins).

**Write** `notes/proofs/middle_case.md`: one proof of

> *For each 0 < η < 1/2 there is a number N(η), got from η by a finite list of explicit steps, such that every tree with n ≥ N(η) nodes, at least ηn leaves and at least ηn non-leaves is graceful.*

F. Folz proved this without the explicit N(η). What we add is only the way to N(η).

**Parts, cited as statements, not copied:**
* [supplies_B](../proofs/supplies_B.md) (Lemmas 1, 2, §3.4: Proved)
* [opening_B](../proofs/opening_B.md) (Lemma O2: Proved; §§7 to 10 need F1 and F2 of the [fresh reader](../../tools/meet/referee/opening_fresh.md): put them in here)
* [contacts_B](../proofs/contacts_B.md) (Lemma Q: Proved; Lemma C)
* [reserve](../proofs/reserve.md) (Lemmas R, P; its referee works beside you: use the statements, and keep its constants as letters; further counts with error H^(q−1/3))

**To be written out in our own words, with fixed errors:** Folz's §14 (the laws) as changed by the supplies and by s, and the finish (§§15.3, 16), even and saved-node case. [Paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf): read only, nothing of his run or copied; credit where used.

**Form.** §1 the theorem and a table "who hands what to whom": for each join, the exact statement given and the exact statement needed, side by side. §2 the constants in one line, each with its formula or the place of it. Then the proof in the order of the work. Last: N(η) as far as it goes, with a count of the exponentials.

**Ends early if** a join does not fit: then stop, and report the two statements that do not meet. That is worth more than a page that hides it. If the page grows long, deliver §§1, 2 first and push, then go on.
