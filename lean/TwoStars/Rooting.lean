import TwoStars.Tree
import TwoStars.Good

/-!
# A tree as a parent map
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

theorem exists_nearer (c : G.Connected) (root x : V) (ne : x ≠ root) :
    ∃ y, G.Adj x y ∧ G.dist y root + 1 = G.dist x root := by
  obtain ⟨p, hp⟩ := c.exists_walk_length_eq_dist x root
  cases p with
  | nil => exact absurd rfl ne
  | @cons _ y _ a q =>
    refine ⟨y, a, ?_⟩
    have h1 : G.dist y root ≤ q.length := dist_le q
    have h2 : G.dist x root ≤ G.dist x y + G.dist y root := c.dist_triangle
    rw [dist_eq_one_iff_adj.2 a] at h2
    rw [Walk.length_cons] at hp
    omega

/-- **a tree rooted at `root`**: parents are one step nearer, and they give all the edges -/
theorem exists_rooted (T : G.IsTree) (root : V) :
    ∃ R : Rooted V, R.root = root ∧ ∀ a b, G.Adj a b ↔ (a ≠ root ∧ R.par a = b) ∨ (b ≠ root ∧ R.par b = a) := by
  classical
  have h : ∀ x, x ≠ root → ∃ y, G.Adj x y ∧ G.dist y root + 1 = G.dist x root := fun x ne =>
    exists_nearer G T.connected root x ne
  let par : V → V := fun x => if c : x = root then root else (h x c).choose
  have spec : ∀ x, x ≠ root → G.Adj x (par x) ∧ G.dist (par x) root + 1 = G.dist x root := fun x ne => by
    simp only [par, dif_neg ne]
    exact (h x ne).choose_spec
  refine ⟨⟨par, root, fun x => G.dist x root, dist_self, dif_pos rfl, fun x ne => (spec x ne).2⟩, rfl, ?_⟩
  -- the parent edges are all the edges
  set E := (univ.erase root).image (fun x => s(x, par x)) with hE
  have sub : E ⊆ G.edgeFinset := by
    intro e he
    obtain ⟨x, hx, rfl⟩ := mem_image.1 he
    exact mem_edgeFinset.2 (spec x (ne_of_mem_erase hx)).1
  have inj : Set.InjOn (fun x => s(x, par x)) (univ.erase root : Finset V) := by
    intro a ha b hb e
    have na := ne_of_mem_erase ha
    have nb := ne_of_mem_erase hb
    rcases Sym2.eq_iff.1 e with ⟨e, _⟩ | ⟨e1, e2⟩
    · exact e
    · have x := (spec a na).2
      have y := (spec b nb).2
      rw [e2] at x
      rw [← e1] at y
      omega
  have card : G.edgeFinset.card ≤ E.card := by
    rw [hE, card_image_of_injOn inj, card_erase_of_mem (mem_univ _), card_univ]
    have := T.card_edgeFinset
    omega
  have eq : E = G.edgeFinset := eq_of_subset_of_card_le sub card
  intro a b
  show G.Adj a b ↔ (a ≠ root ∧ par a = b) ∨ (b ≠ root ∧ par b = a)
  constructor
  · intro ab
    have : s(a, b) ∈ E := by rw [eq]; exact mem_edgeFinset.2 ab
    obtain ⟨x, hx, e⟩ := mem_image.1 this
    have nx := ne_of_mem_erase hx
    rcases Sym2.eq_iff.1 e with ⟨e1, e2⟩ | ⟨e1, e2⟩
    · exact Or.inl ⟨e1 ▸ nx, e1 ▸ e2⟩
    · exact Or.inr ⟨e1 ▸ nx, e1 ▸ e2⟩
  · rintro (⟨n, rfl⟩ | ⟨n, rfl⟩)
    · exact (spec a n).1
    · exact (spec b n).1.symm

end TwoStars
