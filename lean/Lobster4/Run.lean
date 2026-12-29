import Lobster4.Gen
import Lobster4.Search
import Lobster4.Parity
import Lobster4.Exceptions
import Lobster4.Labelled

/-!
# The computation, as three Boolean tests

Everything the walks *make* (automaton, certificates, the left-over words, the labellings of the few short trees)
comes from untrusted code (`Lobster4.Gen`); everything they are *tested* with is verified.
-/

namespace Lobster4

/-- The 14,096 rows, the file `rows.txt` (SHA-256 `72c1cee4…9124`). -/
def rowsText : String := include_str "rows.txt"

def theRows : Rows := Gen.parseRows abc8 "edabc012".toList rowsText

/-- All the tests on one set of certificates.  Nothing here depends on how they were made. -/
def checkWith (C : Ctx) (rows : Rows) (lm : Array Member) (lcov : Nat → Nat → Nat) (sm : Array Member)
    (scov : Nat → Nat → Nat) (find : State → Nat → Nat → Nat) (missed : List (List Nat)) : Bool :=
  autoOK C.L Gen.turn rows C.A && C.ok &&
  checkLong C lm 0 lcov &&
  checkClean C sm scov &&
  explore C sm find missed 27 [] (init C) 0 1 &&
  missed.all (fun w => exceptionWords.contains w || labelled.any fun e => ofString e.1 == w && witness C.L w e.2)

/-- Rows, automaton, long walk, short walk, left-over words. -/
def checkBuilt (_ : Unit) : Bool :=
  let L := abc8
  let C := Gen.ctx L (Gen.build L theRows)
  let lc := Gen.longWalk C
  let sc := Gen.shortWalk C
  let ix := Gen.indexOf C sc.members
  let missed := (Gen.refusedWords C ix [] (init C) 0 1 #[]).toList
  checkWith C theRows lc.members (fun i l => lc.cover[i * L.length + l]!)
    sc.members (fun i l => sc.cover[i * L.length + l]!) (Gen.finder C ix) missed

/-- None of the listed words has a labelling. -/
def checkNone (_ : Unit) : Bool := exceptionWords.all fun v => !searchWord abc8 v

/-- The two conditions on the letters used by the parity lemma. -/
def checkLetters (_ : Unit) : Bool := paritySafe abc8 && (letter abc8 0 == [])

end Lobster4
