import Lobster4.Gen

open Lobster4 Lobster4.Gen

def timed (name : String) (f : Unit → α) (show_ : α → String) : IO α := do
  let t0 ← IO.monoMsNow
  let r ← IO.lazyPure f
  let s := show_ r
  let t1 ← IO.monoMsNow
  IO.println s!"{name}: {s} [{t1 - t0} ms]"
  (← IO.getStdout).flush
  return r

def main (args : List String) : IO Unit := do
  let L := abc8
  let text ← IO.FS.readFile (args.headD "Lobster4/rows.txt")
  let rows ← timed "parse" (fun _ => parseRows L "edabc012".toList text) (fun r => s!"{r.length} rows")
  let A ← timed "automaton" (fun _ => build L rows) (fun A => s!"{A.nodes.size} nodes")
  let _ ← timed "autoOK" (fun _ => autoOK L turn rows A) toString
  let C := ctx L A
  let _ ← timed "ctx ok" (fun _ => C.ok) toString
  let lc ← timed "long walk" (fun _ => longWalk C) (fun c => s!"{c.members.size} states, {c.refused} refused")
  let _ ← timed "long check" (fun _ => checkLong C lc.members 0 (fun i l => lc.cover[i * L.length + l]!)) toString
  let sc ← timed "short walk" (fun _ => shortWalk C) (fun c => s!"{c.members.size} states, {c.passes} extra passes")
  let _ ← timed "clean check" (fun _ => checkClean C sc.members (fun i l => sc.cover[i * L.length + l]!)) toString
  let ix := indexOf C sc.members
  let ws ← timed "refused words" (fun _ => refusedWords C ix [] (init C) 0 1 #[]) (fun w => s!"{w.size}")
  let missed := ws.toList
  let _ ← timed "explore" (fun _ => explore C sc.members (finder C ix) missed 27 [] (init C) 0 1) toString
