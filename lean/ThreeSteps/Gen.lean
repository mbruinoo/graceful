import ThreeSteps.Walk
import ThreeSteps.Search

/-!
# Making the certificates (**not trusted**: nothing here is used in a proof except as data that is then tested)

Parsing the table, turning rows round, building the automaton, and the two walks that collect certificates.
-/

namespace ThreeSteps.Gen

open ThreeSteps

def parseRow (L : Letters) (chars : List Char) (line : String) : Option (Bool × Stretch) :=
  match line.splitOn " " with
  | kd :: a :: b :: _ :: nums => Id.run do
    let w := if kd == "T" then a else b
    let mut xs : List Nat := nums.map fun t => t.toNat!
    let pop : List Nat → Nat × List Nat := fun
      | [] => (0, [])
      | a :: t => (a, t)
    let mut s : Array Nd := #[]
    if kd == "T" then
      let (a, t) := pop xs; xs := t; s := s.push ⟨a, []⟩
    for c in w.toList do
      let (a, t) := pop xs; xs := t
      let mut brs : Array Br := #[]
      for br in letter L (chars.idxOf c) do
        let (b, t) := pop xs; xs := t
        let mut chs : Array Ch := #[]
        for leaves in br do
          let (y, t) := pop xs; xs := t
          chs := chs.push ⟨y, xs.take leaves⟩
          xs := xs.drop leaves
        brs := brs.push ⟨b, chs.toList⟩
      s := s.push ⟨a, brs.toList⟩
    return some (kd == "T", s.toList)
  | _ => none

def parseRows (L : Letters) (chars : List Char) (text : String) : Rows :=
  (text.splitOn "\n").filterMap (parseRow L chars)

/-- Replace every own number by `(size of its colour) - 1 -` it, and read the spine from the other end. -/
def turn (s : Stretch) : Stretch :=
  let z0 := size false s - 1
  let z1 := size true s - 1
  let rec go : Bool → Stretch → Stretch
    | _, [] => []
    | c, v :: vs =>
      let zs := if c then z1 else z0
      let zo := if c then z0 else z1
      ⟨zs - v.x, v.brs.map fun r => ⟨zo - r.x, r.ls.map fun h => ⟨zs - h.x, h.ls.map (zo - ·)⟩⟩⟩ :: go (!c) vs
  (go false s).reverse

/-! ## The automaton: a trie, then identical subtrees merged -/

structure TNode where
  fin : Nat := 0
  ch : Array Nat
deriving Inhabited

structure Trie where
  nodes : Array TNode

def Trie.new (k : Nat) (t : Trie) : Trie × Nat := (⟨t.nodes.push ⟨0, Array.replicate k 0⟩⟩, t.nodes.size)

def Trie.insert (k : Nat) (t : Trie) (root : Nat) (w : List Nat) (q : Nat) : Trie := Id.run do
  let mut t := t
  let mut n := root
  for l in w do
    let c := t.nodes[n]!.ch[l]!
    if c == 0 then
      let (t', id) := t.new k
      t := ⟨t'.nodes.modify n fun nd => { nd with ch := nd.ch.set! l (id + 1) }⟩
      n := id
    else n := c - 1
  return ⟨t.nodes.modify n fun nd => { nd with fin := nd.fin ||| (1 <<< q) }⟩

structure Min where
  out : Array ANode := #[]
  seen : Std.HashMap (Nat × Array Nat) Nat := {}

partial def minimise (t : Trie) (n : Nat) (m : Min) : Min × Nat := Id.run do
  let nd := t.nodes[n]!
  let mut m := m
  let mut ch := nd.ch
  for l in [0:ch.size] do
    let c := ch[l]!
    if c != 0 then
      let (m', id) := minimise t (c - 1) m
      m := m'
      ch := ch.set! l (id + 1)
  match m.seen[(nd.fin, ch)]? with
  | some id => return (m, id)
  | none =>
    let id := m.out.size
    return ({ out := m.out.push ⟨nd.fin, ch⟩, seen := m.seen.insert (nd.fin, ch) id }, id)

def build (L : Letters) (rows : Rows) : Auto := Id.run do
  let k := L.length
  let np := 32
  let mut t : Trie := ⟨#[]⟩
  for _ in [0:np+1] do t := (t.new k).1
  for (p, w, q) in blkList L turn rows do
    if p < np then t := t.insert k p w q
  for (w, q) in doneList L rows do
    t := t.insert k np w q
  let mut m : Min := {}
  let mut roots : Array Nat := #[]
  for p in [0:np] do
    let (m', id) := minimise t p m
    m := m'; roots := roots.push id
  let (m', troot) := minimise t np m
  return ⟨m'.out, roots, troot⟩

def ctx (L : Letters) (A : Auto) : Ctx := ⟨L, A⟩

/-! ## Finding members that claim less: each member is filed under its rarest item -/

structure Index where
  members : Array Member := #[]
  watch : Array (Array Nat)
  empty : Array Nat := #[]

def items (N : Nat) (s : State) : List Nat := s.I ++ (bits s.Q).map (N + ·)

def subsetSorted : List Nat → List Nat → Bool
  | [], _ => true
  | _ :: _, [] => false
  | a :: as, b :: bs => if a == b then subsetSorted as bs else if b < a then subsetSorted (a :: as) bs else false

def leFast (m s : State) : Bool := (m.Q &&& s.Q == m.Q) && subsetSorted m.I s.I

def Index.find (N : Nat) (ix : Index) (s : State) (ok : Member → Bool) : Option Nat := Id.run do
  let good := fun i => let m := ix.members[i]!; ok m && leFast m.s s
  for i in ix.empty do
    if good i then return some i
  for x in items N s do
    for i in ix.watch[x]! do
      if good i then return some i
  return none

def Index.add (N : Nat) (ix : Index) (m : Member) : Index :=
  let id := ix.members.size
  let best := (items N m.s).foldl (fun (b : Option Nat) x =>
    match b with
    | none => some x
    | some y => if ix.watch[x]!.size < ix.watch[y]!.size then some x else some y) none
  match best with
  | none => { ix with members := ix.members.push m, empty := ix.empty.push id }
  | some x => { ix with members := ix.members.push m, watch := ix.watch.modify x (·.push id) }

def Index.new (N : Nat) : Index := { watch := Array.replicate (N + 32) #[] }

/-! ## The long walk (Machine Lemma A): smallest states first -/

structure LongCert where
  members : Array Member
  cover : Array Nat      -- `cover[i * k + l]`
  refused : Nat

def longWalk (C : Ctx) : LongCert := Id.run do
  let N := C.A.nodes.size
  let k := C.L.length
  let sizeOf := fun (m : Member) => (m.s.I.length + (bits m.s.Q).length) * 64 + (cut + 1 - m.n)
  let mut ix := Index.new N
  let mut cover : Array Nat := #[]
  let mut buckets : Array (Array Nat) := #[]
  let mut low := 0
  let mut refused := 0
  let m0 : Member := ⟨init C, 0, 1⟩
  ix := ix.add N m0
  cover := Array.replicate k 0
  low := sizeOf m0
  buckets := Array.replicate (low + 1) #[]
  buckets := buckets.modify low (·.push 0)
  while low < buckets.size do
    if buckets[low]!.isEmpty then low := low + 1
    else
      let i := buckets[low]!.back!
      buckets := buckets.modify low (·.pop)
      let m := ix.members[i]!
      if !(spells C m.s || m.n ≤ cut || m.k == 3) then refused := refused + 1
      else
        for l in [0:k] do
          let s := step C m.s l
          let kd := kstep C.L m.k l
          let n := min (cut + 1) (m.n + wt C.L l)
          match ix.find N s (fun c => (c.k == kd || c.k == 4) && n ≤ c.n) with
          | some j => cover := cover.set! (i * k + l) j
          | none =>
            let j := ix.members.size
            let c : Member := ⟨s, kd, n⟩
            ix := ix.add N c
            cover := cover.set! (i * k + l) j
            cover := cover ++ Array.replicate k 0
            let z := sizeOf c
            while buckets.size ≤ z do buckets := buckets.push #[]
            buckets := buckets.modify z (·.push j)
            if z < low then low := z
  return ⟨ix.members, cover, refused⟩

/-! ## The short walk: fewest nodes first; states with a refused word below them may not be members -/

structure ShortCert where
  members : Array Member
  cover : Array Nat
  passes : Nat

structure Key where
  s : State
  k : Nat
  n : Nat
deriving BEq, Hashable

def shortPass (C : Ctx) (bad : Std.HashSet Key) : Array Member × Array Nat × Array Key := Id.run do
  let N := C.A.nodes.size
  let k := C.L.length
  let mut ix := Index.new N
  let mut cover : Array Nat := #[]
  -- per level: states to treat, each with the member and letter that wait for a cover
  let mut level : Array (Array (Key × Nat)) := Array.replicate (cut + 1) #[]
  level := level.modify 1 (·.push (⟨init C, 0, 1⟩, 0))
  let mut seen : Std.HashSet Key := {}
  let mut parents : Array (Array Nat) := #[]   -- for every member, the members above it
  let mut badNow : Array Key := #[]
  let mut badMembers : Array Nat := #[]
  for n in [1:cut+1] do
    for (key, slot) in level[n]! do
      let found := ix.find N key.s (fun c => (c.k == key.k || c.k == 4) && c.n ≤ n)
      match found with
      | some j =>
        if slot > 0 then
          cover := cover.set! (slot - 1) j
      | none =>
        let accepted := spells C key.s || key.k == 3
        let isMember := accepted && !bad.contains key
        if !isMember && slot > 0 then badMembers := badMembers.push ((slot - 1) / k)
        if isMember then
          let j := ix.members.size
          ix := ix.add N ⟨key.s, key.k, n⟩
          cover := cover ++ Array.replicate k 0
          parents := parents.push (if slot > 0 then #[(slot - 1) / k] else #[])
          if slot > 0 then cover := cover.set! (slot - 1) j
          for l in [0:k] do
            let m := n + wt C.L l
            if m ≤ cut then
              level := level.modify m (·.push (⟨step C key.s l, kstep C.L key.k l, m⟩, j * k + l + 1))
        else if !seen.contains key then
          seen := seen.insert key
          for l in [0:k] do
            let m := n + wt C.L l
            if m ≤ cut then
              level := level.modify m (·.push (⟨step C key.s l, kstep C.L key.k l, m⟩, 0))
  -- members with a refused word below
  let mut isBad : Array Bool := Array.replicate ix.members.size false
  let mut stack := badMembers
  while !stack.isEmpty do
    let i := stack.back!
    stack := stack.pop
    if !isBad[i]! then
      isBad := isBad.set! i true
      let m := ix.members[i]!
      badNow := badNow.push ⟨m.s, m.k, m.n⟩
      stack := stack ++ parents[i]!
  return (ix.members, cover, badNow)

def shortWalk (C : Ctx) : ShortCert := Id.run do
  let mut bad : Std.HashSet Key := {}
  let mut pass := 0
  let mut res := shortPass C bad
  while !res.2.2.isEmpty && pass < 60 do
    for b in res.2.2 do bad := bad.insert b
    pass := pass + 1
    res := shortPass C bad
  return ⟨res.1, res.2.1, pass⟩

/-- A member found by search, for `explore` (an index past the end if none). -/
def finder (C : Ctx) (ix : Index) : State → Nat → Nat → Nat := fun s k n =>
  (ix.find C.A.nodes.size s (fun c => (c.k == k || c.k == 4) && c.n ≤ n)).getD ix.members.size

def indexOf (C : Ctx) (ms : Array Member) : Index :=
  ms.foldl (fun ix m => ix.add C.A.nodes.size m) (Index.new C.A.nodes.size)

/-- The words to `cut` in `nodes` that are neither built nor parity (to list them; `explore` then re-checks). -/
partial def refusedWords (C : Ctx) (ix : Index) (v : List Nat) (s : State) (k n : Nat) (out : Array (List Nat)) :
    Array (List Nat) := Id.run do
  if (ix.find C.A.nodes.size s (fun c => (c.k == k || c.k == 4) && c.n ≤ n)).isSome then return out
  let mut out := out
  if !(spells C s || k == 3) then out := out.push v
  for l in [0:C.L.length] do
    if n + wt C.L l ≤ cut then
      out := refusedWords C ix (v ++ [l]) (step C s l) (kstep C.L k l) (n + wt C.L l) out
  return out

end ThreeSteps.Gen

namespace ThreeSteps.Gen

open ThreeSteps

/-- A labelling of the items by backtracking (untrusted; the answer is tested by `witness`). -/
partial def findFrom (b0 b1 : Nat) : List Nat → Used → List Nat → Option (List Nat)
  | [], _, acc => some acc.reverse
  | t :: ts, st, acc => Id.run do
    for x in [0:(if colOf st t then b1 else b0)] do
      let st' := after st (t, x)
      if st'.ok then
        match findFrom b0 b1 ts st' (x :: acc) with
        | some r => return some r
        | none => pure ()
    return none

def findLabel (L : Letters) (v : List Nat) : Option (List Nat) :=
  let w := 0 :: (v ++ [0])
  findFrom (colSizes L false w) (colSizes L true w) (w.flatMap (kindsOfLetter L)) Used.init []

end ThreeSteps.Gen
