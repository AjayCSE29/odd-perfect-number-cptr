import AjayOpn.Endgame
namespace AjayOpn
structure EndgameCertificate where
  abun_num : ℕ
  abun_den : ℕ
  product : ℕ
  abun_lt_two : (abun_num : ℚ) / abun_den < 2
  product_gt : 10 ^ 1735 < product
def endgameCertificate : EndgameCertificate where
  abun_num := endgameAbunNum
  abun_den := endgameAbunDen
  product := endgameProduct
  abun_lt_two := endgame_abundancy_lt_two
  product_gt := endgame_product_gt_10_1735
end AjayOpn
