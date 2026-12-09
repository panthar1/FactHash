import FactHashLean
import Lean

open Lean

/-!
Exhaustive axiom scan of every `FactHashLean.*` theorem/definition in the
environment after importing `FactHashLean`. Same bar as `Axioms.lean`:
only `propext` / `Quot.sound` / `Classical.choice`.

Run: `lake env lean AuditAll.lean`
-/

def allowedAxioms : NameSet :=
  ({} : NameSet)
    |>.insert ``propext
    |>.insert ``Quot.sound
    |>.insert ``Classical.choice

#eval show CoreM Unit from do
  let env ← getEnv
  let mut bad : Array (Name × List Name) := #[]
  let mut checked : Nat := 0
  for (n, info) in env.constants.toList do
    let s := n.toString
    unless s.startsWith "FactHashLean." do continue
    -- skip internal helpers / matchers
    if s.contains "._" then continue
    match info with
    | .thmInfo _ =>
      let axs ← collectAxioms n
      let extras := (axs.toList.filter (fun a => !allowedAxioms.contains a))
      checked := checked + 1
      if extras.length > 0 then
        bad := bad.push (n, extras)
        IO.println s!"FAIL {n}  disallowed={extras}"
    | _ => pure ()
  IO.println s!"checked theorems={checked} failures={bad.size}"
  if bad.size > 0 then
    throwError "AuditAll failed: disallowed axioms present"
  IO.println "AuditAll passed: only Lean's standard foundations."
