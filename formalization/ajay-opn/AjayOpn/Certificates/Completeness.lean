import Mathlib
namespace AjayOpn
inductive LeafStatus
  | contradicted | exceedsTarget | abundancy | closedCircumvention
  | awaitingFactorization | awaitingLemma | missingSource
deriving DecidableEq, Repr
structure Leaf where
  id : String
  status : LeafStatus
  justification : Prop
  justified : justification
structure TreeCertificate where
  leaves : List Leaf
theorem TreeCertificate.leaf_justified (t : TreeCertificate) {l : Leaf} (hl : l ∈ t.leaves) :
    l.justification := l.justified
/-- A global completeness claim is exactly the assertion that every leaf is justified;
this definition does not assert it for any actual tree. -/
def TreeCertificate.AllJustified (t : TreeCertificate) : Prop :=
  ∀ l ∈ t.leaves, l.justification
end AjayOpn
