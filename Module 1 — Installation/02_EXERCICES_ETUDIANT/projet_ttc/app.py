"""Mini-application de demonstration TeachMeMore : prix TTC."""
from prix import total_ttc

if __name__ == "__main__":
    prix_ht, taux_tva = 100.0, 0.20
    print(f"Prix HT : {prix_ht:.2f} EUR")
    print(f"TVA : {taux_tva:.0%}")
    print(f"Prix TTC obtenu : {total_ttc(prix_ht, taux_tva):.2f} EUR")
    print("Prix TTC attendu : 120.00 EUR")
