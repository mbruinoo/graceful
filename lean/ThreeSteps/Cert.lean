import ThreeSteps.Run

/-! The two computations, run by `native_decide` (this trusts the Lean compiler). -/

namespace ThreeSteps

theorem checkBuilt_true : checkBuilt () = true := by native_decide

theorem checkNone_true : checkNone () = true := by native_decide

end ThreeSteps
