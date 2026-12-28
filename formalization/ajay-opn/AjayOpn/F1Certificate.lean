import Mathlib

/-! F1 kernel-checked arithmetic certificate.

Primality of P55/F48/C79/p is supplied by external certificates (Lucas/PARI);
the Lean kernel checks the exact product, cyclotomic divisibility, valuations and
orders from those numerals. -/

namespace AjayOpn

def P55 : ℕ := 1750873003478316340279547941031164036142834369489993803
def F48 : ℕ := 252132821529385021815008590984116347088891551647
def C79 : ℕ := 6481170166994655534079413069897739378010012542847499220409027211257025205541317
def cF1 : ℕ := 2861129100487185268145810044497410808847810974059673824558404585509319511792309951255173518891615394142327234426364864388737655664993395106667935483670409867174191924393074629283497
def pF1 : ℕ := 5415699606942862039766237570853629139428513983661871982352022736387247118909703592581287602628494498843115962466632296791463116469182037

theorem f1_product : P55 * F48 * C79 = cF1 := by
  norm_num [P55, F48, C79, cF1]

theorem f1_c_dvd_Phi : cF1 ∣ pF1 ^ 2 + pF1 + 1 := by
  norm_num [pF1, cF1]

theorem f1_P55_dvd_c : P55 ∣ cF1 := by
  norm_num [P55, cF1]
theorem f1_P55_sq_not_dvd_c : ¬ P55 ^ 2 ∣ cF1 := by
  norm_num [P55, cF1]
theorem f1_F48_dvd_c : F48 ∣ cF1 := by
  norm_num [F48, cF1]
theorem f1_F48_sq_not_dvd_c : ¬ F48 ^ 2 ∣ cF1 := by
  norm_num [F48, cF1]
theorem f1_C79_dvd_c : C79 ∣ cF1 := by
  norm_num [C79, cF1]
theorem f1_C79_sq_not_dvd_c : ¬ C79 ^ 2 ∣ cF1 := by
  norm_num [C79, cF1]

theorem f1_order_P55 : pF1 ^ 3 % P55 = 1 := by
  norm_num [pF1, P55]
theorem f1_order_P55_ne : pF1 % P55 ≠ 1 := by
  norm_num [pF1, P55]
theorem f1_order_F48 : pF1 ^ 3 % F48 = 1 := by
  norm_num [pF1, F48]
theorem f1_order_F48_ne : pF1 % F48 ≠ 1 := by
  norm_num [pF1, F48]

end AjayOpn
