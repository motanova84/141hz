import Lake
open Lake DSL

package f0derivation

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "v4.3.0"

@[default_target]
lean_lib F0Derivation where
  roots := #[`F0Derivation]
  globs := #[.submodules `F0Derivation]

lean_lib Invariants where
  roots := #[`Invariants]

lean_lib KappaPhi where
  roots := #[`KappaPhi]

lean_lib BerryKeating where
  roots := #[`BerryKeating]

lean_lib QCAL_SYNC_BRIDGE where
  roots := #[`QCAL_SYNC_BRIDGE]

lean_lib Noesis88 where
  roots := #[`Noesis88]
  globs := #[.submodules `Noesis88]

lean_lib EmergentTime where
  roots := #[`F0Derivation.EmergentTime]

lean_lib TiempoNoetico where
  roots := #[`TiempoNoetico]

lean_lib MicrotubuleCoherence where
  roots := #[`MicrotubuleCoherence]

lean_lib GoldbachCircle where
  roots := #[`GoldbachCircle]
  globs := #[.submodules `GoldbachCircle]

lean_lib PicodePT where
  srcDir := "../../physics"
  roots := #[`PicodePT]

lean_lib OperadorAutoadjuntoH where
  srcDir := "../../physics"
  roots := #[`OperadorAutoadjuntoH]

lean_lib RiemannAdelic where
  roots := #[`RiemannAdelic]
  globs := #[.submodules `RiemannAdelic]

lean_lib QCALPiTheorem where
  roots := #[`QCALPiTheorem]

lean_lib QCALSupport where
  roots := #[`QCAL.Support]

lean_exe f0derivation where
  root := `Main
  supportInterpreter := true
