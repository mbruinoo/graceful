import Lobster4Nine.Run

/-! The two computations, run by `native_decide` (this trusts the Lean compiler). -/

namespace Lobster4.Nine

theorem checkBuilt_true : checkBuilt () = true := by native_decide

theorem checkNone_true : checkNone () = true := by native_decide

end Lobster4.Nine
