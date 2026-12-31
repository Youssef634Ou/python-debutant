def calcul_total(prix, remise=0, frais=5):
    montant_remise = prix * remise / 100
    total = prix - montant_remise + frais

    return total