import ThreeSteps.Gen
import ThreeSteps.Search
import ThreeSteps.Parity
import ThreeSteps.Exceptions

/-!
# The computation, as two Boolean tests

Everything the walks *make* (automaton, certificates, the left-over words, the labellings of the short trees the rows
do not spell) comes from untrusted code (`ThreeSteps.Gen`); everything they are *tested* with is verified.
-/

namespace ThreeSteps

/-- The 11,610 rows, `src/cubic3/k/rows10.txt.xz` unpacked (SHA-256 `96cf1cfe…2081`). -/
def rowsText : String := include_str "rows.txt"

def theRows : Rows := Gen.parseRows abj10 letterChars rowsText

/-- A word left over by the short walk is listed, or a labelling found by search passes the test. -/
def settled (L : Letters) (w : List Nat) : Bool :=
  exceptionWords.contains w ||
    match Gen.findLabel L w with
    | some xs => witness L w xs
    | none => false

/-- All the tests on one set of certificates.  Nothing here depends on how they were made. -/
def checkWith (C : Ctx) (rows : Rows) (lm : Array Member) (lcov : Nat → Nat → Nat) (sm : Array Member)
    (scov : Nat → Nat → Nat) (find : State → Nat → Nat → Nat) (missed : List (List Nat)) : Bool :=
  autoOK C.L Gen.turn rows C.A && C.ok &&
  checkLong C lm 0 lcov &&
  checkClean C sm scov &&
  explore C sm find missed (cut + 1) [] (init C) 0 1 &&
  missed.all (settled C.L)

/-- Rows, automaton, long walk, short walk, left-over words. -/
def checkBuilt (_ : Unit) : Bool :=
  let L := abj10
  let C := Gen.ctx L (Gen.build L theRows)
  let lc := Gen.longWalk C
  let sc := Gen.shortWalk C
  let ix := Gen.indexOf C sc.members
  let missed := (Gen.refusedWords C ix [] (init C) 0 1 #[]).toList
  checkWith C theRows lc.members (fun i l => lc.cover[i * L.length + l]!)
    sc.members (fun i l => sc.cover[i * L.length + l]!) (Gen.finder C ix) missed

/-- None of the listed words has a labelling. -/
def checkNone (_ : Unit) : Bool := exceptionWords.all fun v => !searchWord abj10 v

end ThreeSteps
