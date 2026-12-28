import Mathlib
namespace AjayOpn
/-- A roadblock is closed only by an explicit mathematical proof of its closure
predicate; no search outcome is accepted as a proof. -/
structure RoadblockCertificate where
  M : ℕ
  bound : ℕ
  closure : Prop
  closure_proof : closure
theorem RoadblockCertificate.sound (c : RoadblockCertificate) : c.closure := c.closure_proof
end AjayOpn
